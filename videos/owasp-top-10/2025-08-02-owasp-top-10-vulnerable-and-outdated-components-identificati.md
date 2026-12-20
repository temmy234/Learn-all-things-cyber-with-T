---
title: "🔐 OWASP Top 10: Vulnerable and Outdated Components | Identification and Authentication Failures"
date: 2025-08-02
video_id: 5DdlOKoWfFU
url: https://www.youtube.com/watch?v=5DdlOKoWfFU
series: "OWASP Top 10"
tags: []
---

[Home](../../) | [All OWASP Top 10 videos](./)

# 🔐 OWASP Top 10: Vulnerable and Outdated Components | Identification and Authentication Failures

**Series:** OWASP Top 10 &nbsp; **Published:** 2025-08-02

[![Video thumbnail](https://img.youtube.com/vi/5DdlOKoWfFU/hqdefault.jpg)](https://www.youtube.com/watch?v=5DdlOKoWfFU)

[Watch on YouTube](https://www.youtube.com/watch?v=5DdlOKoWfFU)

## Description

In this video, we dive deep into two critical categories of the OWASP Top 10 – Vulnerable and Outdated Components and Identification and Authentication Failures. Using hands-on TryHackMe labs, we demonstrate how attackers exploit these weaknesses and show practical steps you can take to secure your applications.  
  
✅ What You’ll Learn:  
What are Vulnerable and Outdated Components?  
How attackers exploit outdated libraries, frameworks, and dependencies  
Real-world examples of identification and authentication failures  
Hands-on vulnerability discovery using TryHackMe  
  
💻 Whether you're a beginner in application security or a seasoned professional, this walkthrough will help you understand, detect, and defend against these common vulnerabilities.  
  
🔔 Subscribe for more tutorials on OWASP Top 10 and secure coding practices!  
  
#OWASP #ApplicationSecurity #TryHackMe #Vulnerabilities #EthicalHacking

## Transcript

Hi everyone. So welcome to another episode where I'll be continuing the OAPS top 10. Um in the last lesson we did something on um injection insecure design and security misconfiguration. For this lesson we'll continue with vulnerable and outdated components and then we move slowly to identification authentication failure. I think that will be all for this episode and then I'll just briefly explain the remaining part of the top 10 and wrap up the series on top 10.

So stay tuned. [Music] So like I said, we'll be dealing with vulnerable and outdated components and lastly I'll be looking into identification and authentication failure and I would also explain the few other parts even though we will not go into their labs and I'll wrap up the series with this episode. So I will be sharing my screen. So I'm sharing my screen from here. As you can see, we have gone through uh the labs for you know um broken access control, cryptographic failure, injection, insecure design and security miscon.

Now we will go into the lab of variable and outdated component. If you have been following my channel, you'd understand what variable and outdated components really means. So it means that you maybe on your application you have a part of it or all of it that have been outdated that you have an update version but you have not really updated you know the application or you know whatever it is and it's now vulnerable. So uh for example you know a company did not update their WordPress for a few years and when you look at uh you know using a tool like WordPress scan you will see that their version is 4.6 and it reviews and you know quick research would reveal that 4.6 is vulnerable to unauthenticated rce remote code execution exploits. So there is a database that you can use to check this um you know um exploit I I'll be showing that database when we get into the lab but this is just an example to show you that maybe a company is using a particular application that they've not updated for a long period of time and then this application is now vulnerable which would make it prone to attack you know from attackers.

Um so we have read this part. Now let's go into the what the exploit looks like. As you can see from the screen that you know um we're trying to find an exploit. This is the name of the application. This is the version.

This is software. This is the version. And so we're trying to look for whether this is vulnerable. So the first thing we want to do is to access to start our machine. Now once we start our machine, I'll be able to start the attack box and then I'll quickly go back to the exploit.

So now we know, you know, we know what we're looking for. Uh in some cases we'll just be provided with the software and the version. Um or we run some command to see the version. As you can see in um in the previous labs we did look for a version somewhere using cat/etc/os-re to see the version. Um so in this case we already have the software.

We already have the version. So we'll be checking this exploit database to see if there's something on it. So and remember that we are in this lesson and in this exploit we are more focused on you know on authenticated remote code execution and something around remote code execution. So in this case also we are looking for remote code code execution like is you can see in the image. I'd like to show this exploit first before we then go into the lab that we are supposed to solve.

So I'll be showing you how this exploit look like. I'm just waiting for this machine to to be up. And so um from this um exploit on this database, we can already download the Python document that contains the exploit would have it in. Once we have it in and we correct some errors on it, we'll just run this command. And once we run the command, we'll be able to see that now you know we can the exploit is visible.

All right. And then we will use this same um way to actually open up the exploit for our own lab also. But you know enough of talking and let's go to exploit database. So I'm just copying the link and then I'm using Firefox rather paste the link in and see how it looks like. So this is how the database looks like.

Um then we can use the name of the software to search. So sometimes when you are doing research about to see whether an application is vulnerable, you could also check something like this for educational purpose only. You could also check something like this just to see if there's something on exploit database. So because this is the one we interested in and this is the exploit itself, we can download it from here. So let's say we download the exploit.

You see it downloaded. Now it's downloaded is a Python file and we can now go into the uh into the terminal to run that command. So because it's a Python file, we can use Python you know to run the command on that file. Can see the name of the name of the file is 47 py. So if we run it, it will come back with an error.

An error that something is wrong that we need to you know comment out. Like you can see something is not defined. So we need to comment it out from the explanation here. Um you see this line needs to be commented. So because the line needs to be commented, we can just nano and go to the file.

Again like I mentioned that you can use nano as an editor in previous lesson. So you can nano and go into the file. As you can see this is what they are referring to the CV 2019. So you just need to scroll there and comment it out. And what does it mean to comment it out?

Just had an ash and you've commented it out. Now you need to save it. So control O okay and control exit. Then you're back. So it's saved correctly now.

And if you run it as Python, you know, and then add your host. As you can see from the screen, your local host is what you need to add in this case. Sorry. I mean, I did it even without adding the locals to be honest. So, and here we go.

So, we have the result. Um, yeah, we have the result. And so because we have been able to achieve it with this example, we then you know click complete because we don't need anything. Now we go into our lab. So in the lab they ask us to navigate to this page and I will open the now it's very simple this way I'm explaining it but is normally other than this when you don't know what you're looking for here we have an idea we know that this application is vulnerable we already know that it's a vulnerable application normally you should be testing to see if it's vulnerable.

But in this case, you already have an idea that it's vulnerable. Now, we need to check this on exploit database in relation to anything that has remote code execution. Remember this is our focus mainly. This is our focus. So, I would be using different keyword.

You can use something like online bookstore. And I think when I decide to use online bookstore, I didn't see anything related. So I decided to space out you know bookstore and then checking through to see if I can see anything related to remote code execution. This is where it is from this point. This um tick actually show that they verify this exploit.

This you know times shows that is yet to be verified. So we are good with this one because it's also verified. Even if it's not verified I think you know a lot of people are working on the database. So we download this also as a file. Now again like we did initially we go to our terminal we already know the name of the file.

So we go to our terminal and we we impute the name of the file. In case you don't know the name of the file that's fine you can always ls and try to see the name of the file. I showed you what ls means. So as you can see we have two files. The first one was the one we initially used for the exploit.

Now the second one is the one we just downloaded. So if you use the same command let's see what this has to be. Okay. So we need to put the URL of the website. Remember I was trying to add the host at some point but you know we didn't need it.

Now we need to actually put this URL. I'll copy it. We need to actually had it to be able to access that exploit. So now we have it and it's asking whether we want to launch the shell, we say yes. Now we have an error and because this um this room is actually not a very recent room.

So you know I was having this error and trying to see you know how to get by. But then I discovered that we don't actually have to use um just Python. Python 3 would work better actually. So I added three to this. And then it's asking for yes or no.

Of course is yes. And then the shell is launched. So with this remote code execution means that you can just impute code that would remotely execute itself. So in this case they said we should look for the content of this file. This is a file that we can access through this shell.

So they said we should look for the content. Remember I told you what cats can do. Cats can display things. Remember that I mentioned that cats can display things. Nano can edit things.

So with cats I can easily just go into that directory and see what is inside. And as you can see I already have my flag. Is that simple? If it's a whole bunch of lot of things then maybe you can also search through to see where your flag is and as simple as that you already have our flag. Now that um lab is done and let's go to identification and authentication failures.

If you are again also following my lesson you will have an idea what identification authentication failure means. You know authentication is you your username password authentication is oh okay the system is checking does this user actually you know is this user actually a valid user and then the last one authorization is okay what can the user do I explained these three concepts before in the past so authorization is oh can the user login what else can they do can they make purchases can they log in as admin or not if it's a if it's a no then the authorization will fail you know that kind of thing so There there are three concepts identication, authentication and authorization. So they were trying to you know explain different attacks that could occur uh in when there is a flaw in authentication mechanism. So we have the brute force attack you know use of weak credentials when people are using common password we have weak session cookie where attackers can actually steal your cookie and all of those. Now that's what the authentication mechanism is trying to explain.

So let's go into you know what it could mean when there is a failure. Now in real life you would have to be checking for different things. Now this is a a lab a lab a room lab that is already structured in a way. But if you're trying to check if an application or website have identification authentication failure, that means you would have to check for different things just random things that you think might pass through just to be sure until you see that oh okay there is a flaw in this application there about. So we are going to be using this this uh website.

I would be logging. I would I would add it to the browser and see. So this is what it looks like. It's just a built up and they said learn about attacking authentication. Now we want to use it to attack authentication.

They said try to register with daring as a username. So here by default we see sign in, we see register. They say we should register with daring. So, I'll just come up with random stuff for the email and the password. Let's say I want to use cex at gbi.

I whatever. And then I want to use a password that I think will be nice and then what this uh you know it returns an error that the user already exist. Now this this is not a very good way to return error. Like I mentioned initially that errors error message have to be very very generic in order for attackers not to pick information from there from this um you know information. We already know that therein actually exists on the platform now it exists right.

Okay, let's try to register with as you can see with what they asking us a space before daring to see if that goes well. So a space before daring. I'll just use another email random email or something. Then I would also use a password a password now. Not now.

So space daring already start successfully. Now they said what is the flag that you can find in their account. So let's try to log into space daring and I would put the password that I created for it and see if we are able to log the account. It's so simple. We're able to log the account.

Now in this case we shouldn't be able to access Darin's account really but we are able to because there is an authentication identification authentication failure right and if we use the same trick if we use the same space trick to actually see if we can log into author's account so again I'll go through the same thing the exact same thing log log out and then try to register with account. We can check that an account like that actually exists. So I'll just use you know a random email one more time and then I'll fix a password here just random password and see if this user already exists. Now the website you know told us that the user is already registered. So in that case we can try to register you know a space before the name and just put a a random email again and then random password like I mentioned before sorry to be sure of the password so that we can use it to login.

So random. Now they've successfully registered this. Let's now log in with that account. So space at then the password. Now we have a flag in author's account and I will just copy it and then paste it here and submit.

Let's see. Oh, we already you know finished um that lab. They are very simple. Now we have you know three more um stuff 10 vulnerabilities that I won't be going into. I'll just briefly explain them.

Like I mentioned when the series started there is a software and data integrity failure. There is security login and monitoring failure and the last one is server side request forgery. So software and data integrity failure. You already know what integrity means. It means that you know a data is passing through unmodified.

So when there is a failure means that it is actually modified. That's that's what the failure is actually trying to you know talk about. So uh you know they started also with what is integrity. So when you can access things and you can modify them then there is a failure. So uh security logging and monitoring failure and this part is you know I mentioned in last class about threat modeling and that we are checking for repudiation.

So um repudiation you know one of the core fundamentals of cyber security is non-repudiation. So it means that we make sure that the system operates in a way that nobody can actually deny that they've performed an action. So when there is repudiation when we are checking for repudiation in threats modeling we are trying to see if a user can perform an action and there's no trail for it. So when there is a security login and monitoring failure it means that an attacker can actually get into your system perform different action without leaving a trail and they do it a lot get into your system you know don't leave a trail and they start to do C toC like you know command and control in your system without leaving a tree you know that kind of thing. So that's when logging and monitoring failure you know actually happens.

So there's no the monitoring is not properly logging all of the action they are performing you know the uh logging details maybe to the same tool is not properly you know getting all the information. So server side request forgery also is when an attacker is imputing a script that gets a resource from the server something around that. So I hope that this lesson has been very useful to somebody and then see you next time. [Music]

---

## More in OWASP Top 10

- Previous: [🎯 OWASP Top 10 Explained with TryHackMe Labs🔐](2025-07-26-owasp-top-10-explained-with-tryhackme-labs.md)
- Next: [🔐Video Recap: OWASP Top 10, Nmap & Metasploit 🚀](2025-08-24-video-recap-owasp-top-10-nmap-metasploit.md)
