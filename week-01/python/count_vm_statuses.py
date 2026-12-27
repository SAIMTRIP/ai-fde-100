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
        status = vm.get("status")
        if status:
            if status in status_counts:
                status_counts[status] += 1
            else:
                status_counts[status] = 1
                
    return status_counts


if __name__ == "__main__":
    # Example usage
    vms = [
        {"id": 1, "status": "running"},
        {"id": 2, "status": "stopped"},
        {"id": 3, "status": "running"},
        {"id": 4, "status": "terminated"},
        {"id": 5, "status": "stopped"},
    ]
    
    counts = count_vm_statuses(vms)
    print(counts)  # Output: {'running': 2, 'stopped': 2, 'terminated': 1}

# Test cases
assert count_vm_statuses([]) == {}
assert count_vm_statuses([{"id": 1, "status": "running"}]) == {"running": 1}
assert count_vm_statuses([
    {"id": 1, "status": "running"},
    {"id": 2, "status": "stopped"},
    {"id": 3, "status": "running"}
]) == {"running": 2, "stopped": 1}