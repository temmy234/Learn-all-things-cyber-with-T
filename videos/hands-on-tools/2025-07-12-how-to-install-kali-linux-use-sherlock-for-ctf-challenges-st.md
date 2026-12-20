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

Hi everyone. Um, welcome to another episode on learn all things in cyber with T. As I promised you that we are going to be shuffling between hands on practices and then I would also be teaching once in a while. I'll be bringing in different specialists also who will be able to train you know newbies, people that are just coming into the industry unanswered. So for this episode, we have a specialist.

He'll be teaching you and taking you through how to install Kali Linux. And once he's done with that, he would also show you a very popular open-source Intel tool. And I'll explain this a little bit. Um he'll be showing you that tool and how you can use that tool you know to perform different recognitions you know to get username of somebody you're trying to research and this is very useful for people who are into you know security research you know investigators people are ethical actors and the rest so it will take you through I won't be the one doing this episode I'm just doing the introduction so it will take you through how to install kalin Linux on your um virtual box. I use Oracle virtual box, but I think he's using something else.

I think VMware. He'll take you through how to, you know, install it and have it running. And he would also be showing you what Sherlock is. So, Sherlock is an open-source Intel tool that is usually used for social media in Intel. And what it does is that it helps you to get information about somebody when you have their username.

So when you have their username, it will help you to get all the information across different social media platform including even links to their profile. So he'll be taking you through. He has um a specific a specific example you'll be using to help you see how it works. And if you don't already have Sherlock installed, I will be putting in the comment of the video how you can get clone it from a GitHub um project, how you can clone it and then start to use it. So I'll put that into the comment but it will take you through the video on how to install Kali Linux and how to start using Sherlock.

I hope it's helpful to somebody. See you in the next episode. [Music] Um today in this video I'll be teaching you how to install Kali Linux. First of all you go to kali.org. Go to kali.org because that's their regular site or um downloading the ISO file.

So in this video I'll be teaching you how to download and install Kali Linux in a virtual box. Yes. So when you go to kali.org you go to download. Yes. You look for installer image right?

Yes this installer image right. You can see it here. they have two um versions for virtual machine but of recent I think about starting from 2023 upward I think I don't think this works again so we use this now yeah so you go and look for um the offline version which is this one and it's 4 um 1 gig right so you click on um it and it should download by now. Okay. Yeah, it's already downloading.

Actually downloaded my virtual box. So, it was already pre ready. But if you want to get your virtual box, you can go to VMware.com or you can go to updown and download the latest version of um the workstation in the VMware or the virtual box. any of the tool you can actually download them. So now let's dive into installing um our um our K Linux ISO file.

So you create a new machine, right? So we go here, right? Uh yeah, we browse because we I have Windows and I have Kali. So we browse. Yes.

So you can see the Kali ISO image has been downloaded already. So this is it. You click on it and you open it. So you um click on next. Um you choose Linux.

Go back. You are going to use Yeah, it's going to the Debian. Yeah, you're going to choose Debian, not Buntu. You choose Devian X1164 bit. Debian 1164 bit.

Then you click next. Then you give it whatever name you want. Like me, I may give it Caddy. Yeah. So we move ahead.

Then you allocate a particular storage to it. So I'm going to be allocating um 30 gig right so that I can be able to have better performance but recommended size is 20 gig if you want it to have more storage you can actually increase it so then you move finish right so when you finish it's going to open the virtual box this is it so you can kickstart your Right. So you click on it so that you can create a navigation. Then you come back to graphical install. Right?

And click enter. So it's going to be loading the graphical interface of um my Cali, right? So it's going to be loading the graphical interface of my Cali. So you select English. You select English, then um select your location.

Um obviously I'm in Nigeria, so I'll pick Nigeria. Yes. Then what English do I want? I'm American English, right? So it's going to be installing on my hardware.

So it's going to be booting it, right? So let's wait. Right [Music] then move ahead right um yes username for account this then I'll enter my password Thanks. So, I'll end it again. So, then I'll continue.

Right. It's going to be setting off other configurations. So you select the entire D here. Continue. Yes.

All files in one partition recommended. Continue. Um. Yes. Yes, you click on yes.

So, you're going to continue after um doing this thing. Just um leave the network setting this way. So, you continue and your Cali is already up. [Music] In this video, you'll learn how to find real people using um Sherlock and Wayback Machine. Now, Sherlock is the ultimate social media finding tool, right?

It does is that when you impute a username, it gives you all social media accounts related to that particular person, right? So sometimes the information you get may not be accurate but if you're looking at a specific target if you know the target you're looking for definitely Sherlock will be able to bring relating to that target right so now as for the way back machine or web archive right it's called web archive for a reason it stores information way back information people may have deleted from the internet so when they say the internet never forgets It indeed never forget. So in this video, we'll be solving a CTF called the invincible and let's I'll be walking you through how I investigate real world cases and scenario and all. So let's dive in. So our threat intelligence team has noticed a suspicious behavior from the user Simmanso.

Can you trace him and find what he's trying to hide? Right. So let's dive in. So note in this um in this cyber talent um CTF they gave us a name a social media account called a name random user account called suranzo. So what what are we going to do as an investigator?

So now we we're going to copy this name, right? And we head over to um my Kali to actually get information about this guy using Sherlock. So um what we going to do be doing is that we going to be actually looking for Sor Manzo's account. So we are going to be looking for our account belonging to Sor Manzo, right? So what we are going to do is that we type in Sherlock Sormans, right?

So Sherlock is actually going to help us do the work of setting out all accounts belonging to Sormans. Yeah. So all user all accounts belonging to Sor Manzo would be brought out by Shell. So in a rework case right what I do normally is that I go through each and every account to actually check for my specific target right so and when you go through each account you check oh is this um information actually belonging to my target or is this information belonging into someone else. It helps you to streamline information and once you get information belonging to your target then you start roving around different um account that belongs to your target so that you can actually get maybe the information you were asked to actually get.

Maybe it could be possibly a date of birth, a particular pose that the person made. Um it could be anything, right? Maybe it could be anything that the person posted on social media. So we have um his username from all.com. We have his username from discourse.

We have his username from freelance.hb. We have library thing. We have and all you can see right. So we have approximately about 13 social media accounts that were actually given to us by shell. Now what I normally do like I said is that I check down each account to my target right so but now this is a CTF I've already solved and I already know this specific account I'm going for which is discourse this particular account this account solving this CTF for the first time I discovered this account had more juicy information than the rest right so we are going to copy this link right and head over to um my browser open up this link and see what this link has in store for me.

Right? So, you open a new tab. Now, we already have an account belonging to Cromano. Right? So, we are going to um review the account.

Right? Check what's there and see what's what is hiding. He said he's hiding something, right? So, as I here, we could see has nine followers. Let's go over to the badge.

Right. Okay. There's nothing in the badge. Explore. There's nothing in explore.

Then favorite. So has a favorite discussion here. Then we head to about. Oh, there's something he said. Oh, you you found me.

Never mind. I knew that you find me anyway. So I deleted my flag D. Not all what you need. more what you need will be on your way back.

Right? So he actually gave us a clue. Right? He says, "Oh, how you find me?" Never mind. I knew that you anyway.

So I your flag B not all what you need will be on your way back. So now it actually give us a clue that okay, what you may need will be on way back. So, and this um show that he joined um on March 5, 2021. So, we are going to be going back to the way back machine to actually check for this particular date. Right.

So, we are going to be going to the web archive. So, um yes, this is the web archive, right? So this is where most um stuffs are being stored back in the days. I think it was created in the '9s, right? So it stores a lot of information about the past URLs.

So much to find, right? So now what we're going to do is we're actually going to have or copy Sor Manzo's, right? and let's see what we have about man way back machine. So let's go over here. Um okay let's see what um the way back machine has about we enter the specific URL which is this.

So if you notice that if you noticed he said he joined March 5, 2021 right and you can see the specific date joined right in real world scenario investigating cases I've learned a lot about cases right you check for specific dates most times it takes a lot of research and a lot of sitting down to actually analyze the information you have at hand we are going to review that specific speific date we have about on that particular date. So if you notice that a lot of screenshot has been captured due to revolving right. So this was the first capture you can see that it has over 24 captures along with the last capture was done on 12th of May 2020. Right? So you can see that we've actually found our flag right which is flag archive usually contain useful information right so on this date that's 5th of March 2021 this page was actually recorded and as at the time of recording so only had zero followers zero comments um zero recommendations and zero following so we have our flag here.

And what we're going to do is that we're going to copy flag and head over to cyber talent. Then in our flag, then we submit. Notice that flag got success successful. So in real world cases, this is a CTF. In real world cases, it takes longer time for analysis to break down.

This is TF. It's already programmed vulnerable. So in real life scenarios, you have to every single comment, every single um post, every single thing trace down the digital footprint of the person you're looking for. So thank you for watching. See you on the next one.

[Music]

---

## More in Hands-on Tools

- Next: [Nmap & Wireshark \| Network Scanning & Traffic Analysis](2025-08-09-nmap-wireshark-network-scanning-traffic-analysis.md)
