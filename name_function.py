def get_usersname(first_name, last_name, middle_names =""):
    """Getting name of user"""
    if middle_names:
        full_name= f"{first_name} {last_name} {middle_names}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()