def greet (name,time) :
    if 12 <= time <= 16:
        greeting = "good afternoon"
    elif 16 <= time <= 20:
        greeting = "good evening"
    elif 20 <= time <= 24:
        greeting = "good night"


    print(f"hello {name} { greeting}")


#------main
greet('ashwin',19)
greet('abc',22)