def add_permission(file, username):
    if username not in file.acl:
        file.acl.append(username)

def check_permission(file, user):
    return user.username in file.acl
