def waitprint(*args, **kwargs):
    """Print the message and wait for the user to press Enter."""
    print(*args, **kwargs)
    input("")

waitprint("Hi")
waitprint("how are you?")
waitprint("Good?")
waitprint("Aight bet, nice.")
waitprint(".")
