url = input("Enter the URL: ")
protocol = url.split(":")[0]
print("Protocol:", protocol)
domain = url.split(".", 2)[1]
print("Domain:", domain)
page = url.split("com")[1]
print("Page:", page)
