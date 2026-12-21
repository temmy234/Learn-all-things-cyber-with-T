---
title: "🔍 How to Install Kali Linux & Use Sherlock for CTF Challenges | Step-by-Step Guide 💻"
date: 2025-07-12
video_id: WOGUd_YEjHE
url: https://www.youtube.com/watch?v=WOGUd_YEjHE
series: "Hands-on Tools"
tags: []
---

[Home](../../) | [All Hands-on Tools videos](./)

# 🔍 How to Install Kali Linux & Use Sherlock for CTF Challenges | Step-by-Step Guide 💻

**Series:** Hands-on Tools &nbsp; **Published:** 2025-07-12

[![Video thumbnail](https://img.youtube.com/vi/WOGUd_YEjHE/hqdefault.jpg)](https://www.youtube.com/watch?v=WOGUd_YEjHE)

[Watch on YouTube](https://www.youtube.com/watch?v=WOGUd_YEjHE)

## Description

In this video, you'll learn how to install Kali Linux from scratch and use the powerful Sherlock tool to track usernames across multiple platforms — a vital OSINT skill for CTF (Capture The Flag) challenges and ethical hacking!  
  
🎯 What You'll Learn:  
  
How to install Kali Linux (VirtualBox/VMware or bare metal)  
  
How to set up Sherlock on Kali  
  
How to use Sherlock to gather OSINT on usernames  
  
Solving a basic CTF challenge using Sherlock  
  
🔧 Tools Used:  
Kali Linux 2024.X (latest)  
Sherlock (GitHub-based OSINT tool)  
Terminal & Linux basics  
  
git clone https://github.com/sherlock-project/sherlock.git  
cd sherlock  
python3 sherlock (username)  
  
🔥 Whether you're a beginner in cybersecurity, a CTF enthusiast, or preparing for OSCP/CEH, this video will give you hands-on experience with real-world recon and OSINT techniques.  
  
📌 Don’t forget to:  
👍 Like the video  
📥 Subscribe for more cybersecurity walkthroughs  
🛎️ Turn on notifications for new hacking tutorials  
  
👇 Drop your questions or CTF write-up requests in the comments below!  
  
#KaliLinux #SherlockTool #OSINT #CTF #EthicalHacking #Cybersecurity #TryHackMe #HackTheBox #KaliInstall #CyberSecTutorial

## Chapters

- [00:00:00](https://www.youtube.com/watch?v=WOGUd_YEjHE&t=0s) Introduction to OSINT
- [00:02:42](https://www.youtube.com/watch?v=WOGUd_YEjHE&t=162s) Installing Kali Linux
- [00:09:14](https://www.youtube.com/watch?v=WOGUd_YEjHE&t=554s) Using Sherlock for recon
- [00:13:33](https://www.youtube.com/watch?v=WOGUd_YEjHE&t=813s) Analyzing profile clues
- [00:15:15](https://www.youtube.com/watch?v=WOGUd_YEjHE&t=915s) Wayback Machine investigation

## Transcript

Hi, everyone. Welcome to another episode on Learn Out in Cybersecurity. As I promised you that we are going to be shuffling between answer on practices and then I would also be teaching once in a while. And we're bringing in different specialists also who will be able to train, you know, newbies, people that are just coming into the industry unanswered. So for this episode, we have a specialist. He'll be teaching you and taking you through how to install Kali Linux. And once it's done with that, he would also show you a very popular open source Intel tool. Now, let's send this a little bit. And we'll be showing you that too.

And now you can use that to, you know, to perform different reconnaissance, you know, to get username of somebody you're trying to research. And this is very useful for people who are into, you know, security research, you know, investigators, people who are ethical hackers and the rest. So it will take you through, I won't be the one doing this episode, I'm just doing the introduction. So we'll take you through how to install Kali Linux on your virtual box, a user or a virtual box, but I think he's using something else I think VMware.

He'll take you through how to, you know, install it and have it running. And he would also be showing you what Sherlock is. So Sherlock is an open source Intel tool that is usually used for social media in Intel. And what he does is that it helps you to get information about somebody when you have their username. So when you have their username, it will help you to get all the information across different social media platform, including even links to their profile. So we're taking you through. He has a specific example you'll be using to help you see how it works.

And if you don't already have Sherlock installed, and we put in the comments of the video, how you can get clone is from a GitHub project. How you can clone it and then start to use it. So put that into the comment, but it will take you through the video. Now to install Kali Linux, now to start using Sherlock. I hope it's helpful to somebody. See you in the next episode.

Today in this video, I'll be teaching you how to install Kali Linux. First of all, you go to Kali.org or to Kali.org, because that's their regular site on downloading the ISO file. So in this video, I'll be teaching you how to download and install Kali Linux in a virtual box. Yes. So when you go to Kali.org, you go to download. Yes, you look for installer image, right? Yes, this installer image, right? You can see it here. They have two versions for virtual machine. But of recent, I think about starting from 2023 upward. I think I don't think this works again. So we use this now. Yeah, so you go and look for the offline version, which is this one, and it's 4.1 gig, right? So you click on it, and it should download by now. Okay. Yeah, it's already downloading. Actually, it downloaded my virtual box. So it was already pre-ready. But if you want to get your virtual box, you can go to vmo.com or you can go to opt-down and download the latest version of the workstation. It's actually the VMware or the virtual box. Any of the two, you can actually download them. So now let's dive into installing our

Kali Linux ISO file. So you create a new machine, right? So we go here, right? Yeah, we browse because I have Windows and I have ISO. We browse. Yes, so you can see the Kali ISO image has been downloaded already. So this is it. You click on it and you open it. So you click on Next. You choose Linux. Go back. Not Ubuntu. You are going to use, yeah, it's going to be the Debian. Yeah, you're going to choose Debian, not Ubuntu. You choose Debian X 1164 bit.

Debian 1164 bit. Then you click Next. Then you give it whatever name you want. Like me, I may give it Kali. Yeah, so remove ahead. Then you allocate a particular storage to it. So I'm going to be allocating 30 gig, right? So that I can be able to have better performance. Well, recommended size is 20 gig. If you wanted to have more storage, you can actually increase it. So then you move finish. Right? So when you finish, it's going to open the virtual box. This is it.

So you can kickstart your Kali. Right? So you click on it so that you can create a navigation. Then you come back to graphical install. I can click enter. So it's going to be loading the graphical interface of my Kali. Right? So it's going to be loading the graphical interface of my Kali. So you select English. You select English. Then select your location. Obviously, I'm in Nigeria. So I'll pick Nigeria. Yes. Then what's English that I want? American English. Right? So it's going to be installing on my hardware. So it's going to be putting it. Right? So let's wait.

Then move ahead. Right? Yes. Use a new account. Yes. Then I'll enter my password. Right? So I'll enter it again. So then I'll continue. Right? It's going to be setting off other configurations. So you select the entire Dixie. Continue. Yes. All files in one partition recommended. Continue. Yes. Yes. You click on yes. So you're going to continue after doing this thing. Just leave the network setting this way. So you continue. And your Kali is already up. In this video, you'll learn how to find real people using Sherlock and Wayback regime. Now, Sherlock is the ultimate social media fighting tool. Right? It does is that when you impute a username, it gives you all social media accounts related to that particular person. Right?

So sometimes the information you get may not be accurate, but if you're looking at a specific target, if you know the target you're looking for, definitely Sherlock will be able to bring a little bit into that target. Right? So now as for the Wayback machine or Web Archive, right? It's called Web Archive for Erasing. It stores information Wayback. Information people may have deleted from the internet. So when they say the internet never forget, it indeed never forget. So in this video, we'll be solving a CTF called Invincible.

Unless I'll be working you to how I investigate reward cases and scenario and all. So let's dive in. So our chat intelligence team has noticed a suspicious behavior from the user Sory Manzo. Can you trace him and find what he's trying to hide? Right? So let's dive in. So note, in this, in this cyber talent CTF, they gave us a name, a social media account called a name random user account called Sory Manzo. So what, what are we going to do as an investigator? So now we are going to copy this name, right? Sory Manzo. And we head over to my colleague to actually get information about this guy using Sherlock. So what we're going to be doing is that we are going to be actually looking for Sory Manzo's account. So we are going to be looking for our account belonging to Sory Manzo. Right? So what we're going to do is that we type in Sherlock

Sory Manzo. Right? So Sherlock is actually going to help us do the work of fetching out all accounts belonging to Sory Manzo. Yeah. So all users, all accounts belonging to Sory Manzo would be brought out by Sherlock. So in a real world case, right? What I do normally is that I go through each and every account. So actually check for my specific targets. Right? So and when you go through each account, you check, oh, is this information actually belonging to my target? Or is this information belonging to someone else? It helps you to streamline information. And once you get information belonging to your target, then you start moving around different accounts that belong to your target so that you can actually get maybe the information you were asked to actually get maybe it could be possibly a date of birth, a particular post that the person made. It could be anything, right? Maybe it could be anything that the person posted on social media. So we have his username from alllink.com. We have his username from discourse. We have his username from freelance.hbr. We have library. We have my address and all you can see, right? So we have approximately about 13 social media accounts that were actually given to us by Sherlock.

Now what I normally do, like I said, is that I check down each account belonging to my target. Right? So but now this is a CTF I've already solved. And I already know the specific accounts I'm going for, which is Sory Manzo discourse, this particular account. This account solving this CTF for the first time, I discovered this account had more juicy information than the rest. Right? So we are going to copy this link, right? I head over to my browser, open up this link and see what this link has installed for me. Right? So you open it up.

Now we already have an account belonging to Sory Manzo. Right? So we are going to review the account. Right? Check what's there and see what Sory Manzo is hiding. You said he's hiding something. Right? So as I hear, we could see Sory Manzo has a knife for us. Let's go over to the badge. Right? Okay. There's nothing in the badge. Explore. There's nothing in explore and favorize. Sory Manzo has had a favorite discourse over here. And we had to about, oh, there's something he said, oh, you fact, you found me. Never mind. I knew that you would find me anyway. So I deleted my flag B, not all what you need, not all what you need to be on your way back. Right? So he actually gave us a clue. Right? He says, oh, how do you find me? Never mind. I knew that you would find me anyway.

So I picked your flag B, not all what you need to be on your way back. So now it actually gave us a clue that okay, all you may need will be on my way back. So and this show that he joined

on March 5, 2021. So we are going to be going back to the way back machine to actually check for this particular date. Right? So we are going to be going to the web archive. So yes, this is the web archive. Right? So this is where most stores are being stored back in the days. I think it was papered in the 90s. Right? So it stores a lot of information about the past URLs, so much to find. Right? So now what we are going to do is they're actually going to have a copy. Sorry, Manzo, right? And let's see what we have about sorry, Manzo, the way back machine. Let's go over here. Okay. Let's see what the way back machine has about sorry, Manzo.

We enter the specific URL which is this. So if you notice that if you noticed he said he joined on March 5, 2021. Right? And you can see this specific date actually joined. Right? He knew what scenario and investigating cases have learned a lot about cases. Right? You check for specific dates. First times it takes a lot of research and a lot of sitting down to actually analyze the information you have at hand. We are going to review that specific date. We have about sorry, Manzo, on that particular date. So if you notice that a lot of screen show has been captured due to revolving. Right? So this was the first capture. You can see that it has about 24 captures. The last capture was done on 12th of May, 2025. Right?

So you can see that we've actually found a flag, right? Which is archive usually contain useful information. Right? So on this date, that's 5th of March, 2021. This page was actually recorded. And at the time of recording. Sorry, Manzo, only had zero followers, zero comments, zero recommendations and zero following. So we have our flag here. And what we're going to do is that we're going to copy a flag and head over to cyber talent. Then in future flag, then we submit. Notice that our flag got successful. So in reward cases, this is a CTF. In reward cases, it takes longer time for analysis to break down. This is a CTF. It's already programmed. So in real life scenarios, you have to do every single comment, every single post, every single thing.

It trace down the digital footprint of the person you're looking for. So thank you for watching. See you on the next one.

---

## More in Hands-on Tools

- Next: [Nmap & Wireshark \| Network Scanning & Traffic Analysis](2025-08-09-nmap-wireshark-network-scanning-traffic-analysis.md)
