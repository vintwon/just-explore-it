import subprocess
from bs4 import BeautifulSoup as bs
import re


counter = 0

iii = 0
# ree until we get like 10k url endings
while iii != 9999:
    # curl cmd
    result = subprocess.run(
        ["curl", f"https://www.youtube.com/results?search_query=%22mvi_{counter}.avi%22"],
        capture_output=True,
        text=True
    )
    #beautifulsoup makes this nice and pretty yayyyyy, that way when I get the line of code that has the video link in it,
    # it is less data in the string.
    soup = bs(result.stdout, "lxml")

    with open("curl.html", "w") as f:
        f.write(soup.prettify())


    with open("curl.html", "r") as f:
        content = f.readlines()

    for index, line in enumerate(content):
        if '/watch?v=' in line:
            containingline = content[index]
            match = re.search(r'watch\?v=([^"]+)', containingline)

            if match:
                #append the url ending to urls.txt
                with open("urls.txt", "a") as f4:
                    f4.write(match.group(1) + "\n")
                counter += 1


    iii += 1
