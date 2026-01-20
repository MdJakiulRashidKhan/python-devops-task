vm = {
    "id": "vm-101",
    "ip": "192.168.1.10",
    "status": "running",
    "region": "ap-south-1"
}

vm["status"] = "stopped"
vm["instance_type"] = "t3.large"

print(vm)
