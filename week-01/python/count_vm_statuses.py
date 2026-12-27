def count_vm_statuses(vms):
    """
    Count the number of VMs in each status.

    Args:
        vms (list): A list of dictionaries representing VMs, where each dictionary contains a 'status' key.

    Returns:
        dict: A dictionary with statuses as keys and their corresponding counts as values.
    """
    status_counts = {}
    
    for vm in vms:
        status = vm["status"]
        if status:
            if status in status_counts:
                status_counts[status] += 1
            else:
                status_counts[status] = 1
                
    return status_counts

vms = [
    {"name": "vm-1", "status": "active"},
    {"name": "vm-2", "status": "error"},
    {"name": "vm-3", "status": "pending"}
]

print(count_vm_statuses(vms))