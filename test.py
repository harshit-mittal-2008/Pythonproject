url = input("Enter the URL: ")
# Extract the protocol
protocol = url[0 : url.find(":")]
# Extract the domain
dot1 = url.find(".")
dot2 = url.find(".", dot1 + 1)

domain = url[dot1 + 1 : dot2]
# Extract the page
page = url[url.find("/", dot2) :]

print("Protocol: ", protocol)
print("Domain: ", domain)
print("Page: ", page)
