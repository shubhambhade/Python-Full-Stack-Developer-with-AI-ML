try:
    print("outer try block")
    try:
        print("inner try block")
    except:
        print("inner except block")
    finally:
        print("inner finally block")
except:
    print("outer except block")
finally:
    print("outer finally block")