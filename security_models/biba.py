def can_read(user, file):
    return user.level <= file.level  # No read down

def can_write(user, file):
    return user.level >= file.level  # No write up
