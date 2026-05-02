<img width="3440" alt="image" src="https://github.com/user-attachments/assets/9cee3c5d-1669-43ee-a0a4-9a3a82f2ac70" />

## This is a project I came up with after whatching <a href="https://www.youtube.com/watch?v=dtUamCvdFB0">this</a> youtube video.
If you search "MVI_XXXX.AVI" on youtube where XXXX is a random number, you will likely end up finding a video from 13-17 years ago. Many of the videos are baby videos, weddings, sports clips, social moments, or other clips from life. As someone who deals with chronic suicidality and MDD every single day, I found looking at these videos sparked something in me that sometimes helps me keep going. With this in mind, I had the idea to make a website that automatically picks a video randomly, so you don't have to use the youtube search bar and all numbers will be truly random. 
<h1>The Website is Available at <a href="https://jeit.hackclub.app">This Link.</a></h1>
<img width="3440" alt="image" src="https://github.com/user-attachments/assets/dcb9d7ad-b3b8-4d7b-a8d6-734a2a3b452a" />

# Execution
To start off, I needed some way to get a list of random youtube urls, so I wrote a python script available in the scraper folder of this repository. The script searches youtube for a random number using the previously described search naming convention, and then scrapes the first link, which is usually the one with the exact number searched for. Then it compiles all the different possibilities from 0 to 10,000 and enters the urls into urls.txt. Then from the website javascript, a button is clicked and then an request is sent to the base nodejs server to return a random url from the internal urls.txt file. Then all that's left to do is to display the youtube video in an iframe, and we're all set! 

# Setup
To start, you need to have nodeJS and python installed. You only need python if you are generating the list from scratch. Simply run the main.py file with python to generate a file(this will take some time.) 


Make sure you clone the repository in a safe place.


- Install nginx
  ```sudo apt install nginx```
- Then configure nginx: ```sudo nano /etc/nginx/sites-available/default``` and paste in

```
  server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:3000;

        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;

        proxy_cache_bypass $http_upgrade;
    }
}
```

now save it and run ``` sudo systemctl restart nginx ```

- cd into the cloned repository folder, and then cd into src. From here you can run ``` sudo apt install nodejs npm ```, then run ```npm init -y```, and ```npm install express```.
- from here you can run the ```server.js``` script and you're all set!

