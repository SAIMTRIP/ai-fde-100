def count_vm_statuses(vms : list[dict]) -> dict:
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


""" Write function get_vm_by_id that takes a list of VMs and an ID as input and returns the VM with the matching ID. If no VM is found, return None. """

def get_vm_by_id(vms: list[dict], vm_id:int) -> dict | None:

    """
    Get a VM by its ID.

    Args:
        vms (list): A list of dictionaries representing VMs, where each dictionary contains an 'id' key.
        vm_id (int): The ID of the VM to retrieve.

    Returns:
        dict or None: The VM with the matching ID, or None if no VM is found.
    """
    for vm in vms:
        if vm.get("id") == vm_id:
            return vm
    return None


"""Write a function to validate_vm that takes a VM dictionary as input and checks if it has the required keys ('id', 'status', 'name'). If any key is missing, raise a ValueError with an appropriate message."""

def validate_vm(vm: dict) -> bool:
    if 'id' not in vm:
        raise ValueError('id field is required')
    elif 'name' not in vm:
        raise ValueError("name field is required")
    elif 'status' not in vm:
        raise ValueError("status field is required")
    else:
        return True

if __name__ == "__main__":
    # Example usage
    vms = [
        {"id": 1, "status": "running", "name": "VM1"},
        {"id": 2, "status": "stopped", "name": "VM2"},
        {"id": 3, "status": "running", "name": "VM3"},
        {"id": 4, "status": "terminated", "name": "VM4"},
        {"id": 5, "status": "stopped", "name": "VM5"},
    ]
    
    counts = count_vm_statuses(vms)
    vm = get_vm_by_id(vms, 3)
    isValidate = validate_vm({"id": 1,"status":"active", "name":"VM1"})
    print(counts)  # Output: {'running': 2, 'stopped': 2, 'terminated': 1}
    print(vm)  # Output: {'id': 3, 'status': 'running', 'name': 'VM3'   }
    print(isValidate);

# Test cases
assert count_vm_statuses([]) == {}
assert count_vm_statuses([{"id": 1, "status": "running"}]) == {"running": 1}
assert count_vm_statuses([
    {"id": 1, "status": "running"},
    {"id": 2, "status": "stopped"},
    {"id": 3, "status": "running"}
]) == {"running": 2, "stopped": 1}

assert get_vm_by_id([], 1) is None
assert get_vm_by_id([{"id": 1, "status": "running"}], 1) == {"id": 1, "status": "running"}
assert get_vm_by_id([
    {"id": 1, "status": "running"},
    {"id": 2, "status": "stopped"}  ], 2) == {"id": 2, "status": "stopped"}
assert get_vm_by_id([{"id": 1, "status": "running"}], 3) is None
assert get_vm_by_id([{"status": "running", "name": "VM1"}], 1) is None


assert validate_vm({"id":"1", "name":"VM1", "status":"Active"}) is True

try:
    validate_vm({"name": "VM1", "status": "active"})
except ValueError as e:
    assert str(e) == "id field is required"
else:
    assert False, "Expected ValueError"

try:
    validate_vm({"id": "1", "status": "active"})
except ValueError as e:
    assert str(e) == "name field is required"
else:
    assert False, "Expected ValueError"

try:
    validate_vm({"name": "VM1", "id": "1"})
except ValueError as e:
    assert str(e) == "status field is required"
else:
    assert False, "Expected ValueError"