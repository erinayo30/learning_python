from name_function import get_usersname

def test_first_last_name():
    """Do name like Mark Ben work? """
    username = get_usersname("Mark","Ben")
    assert username == "Mark Ben"

def test_first_last_middle_name():
    """Checking for third name"""
    username = get_usersname("mark", "joe", "james")
    assert username == "Mark Joe James"