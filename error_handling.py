try:
    n=int("str")
    res=100/n

except ZeroDivisionError:
    print("ZeroDivisionError occurs")

except ValueError:
    print("Enter valid Number")

else:
    print("Res is",res)

finally:
    print("Done the calculation!")
