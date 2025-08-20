from flask import Flask, render_template, request, jsonify
import scapy.all as scapy
import socket 
import threading
from queue import Queue
import ipaddress
import json
from datetime import datetime

app = Flask(__name__)

def scan(ip, result_queue):
    """Scan a single IP address for network devices"""
    try:
        arp_request = scapy.ARP(pdst=ip)
        broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
        packet = broadcast/arp_request
        answer = scapy.srp(packet, timeout=1, verbose=False)[0]

        clients = []
        for client in answer:
            client_info = {'IP': client[1].psrc, 'MAC': client[1].hwsrc}
            try:
                hostname = socket.gethostbyaddr(client_info['IP'])[0]
                client_info['Hostname'] = hostname
            except socket.herror:
                client_info['Hostname'] = 'Unknown'
            clients.append(client_info)
        result_queue.put(clients)
    except Exception as e:
        result_queue.put([])

def scan_network(cidr):
    """Scan entire network and return results"""
    results_queue = Queue()
    threads = []
    network = ipaddress.ip_network(cidr, strict=False)

    for ip in network.hosts():
        thread = threading.Thread(target=scan, args=(str(ip), results_queue))
        thread.start()
        threads.append(thread)
    
    for thread in threads:
        thread.join()
    
    all_clients = []
    while not results_queue.empty():
        all_clients.extend(results_queue.get())
    
    return all_clients

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def start_scan():
    try:
        data = request.get_json()
        network_ip = data.get('network_ip', '')
        
        if not network_ip:
            return jsonify({'error': 'Network IP address is required'}), 400
        
        # Validate IP address format
        try:
            ipaddress.ip_network(network_ip, strict=False)
        except ValueError:
            return jsonify({'error': 'Invalid IP address format'}), 400
        
        # Start scanning
        results = scan_network(network_ip)
        
        # Add timestamp
        scan_data = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'network': network_ip,
            'devices': results,
            'total_devices': len(results)
        }
        
        return jsonify(scan_data)
    
    except Exception as e:
        return jsonify({'error': f'Scan failed: {str(e)}'}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
