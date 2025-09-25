def triple_and(bool1, bool2, bool3):
    if (bool1 and bool2 and bool3):
        return True
    else:
        return False
   
print(triple_and(True, True, True))
print(triple_and(True, False, True))
print(triple_and(False, False, False))
