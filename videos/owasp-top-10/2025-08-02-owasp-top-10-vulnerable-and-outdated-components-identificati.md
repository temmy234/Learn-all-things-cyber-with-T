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

Hi, everyone. So welcome to another episode where I will be continuing the OWASP Top 10. In the last lesson, we did something on injection, insecure design and security misconfiguration. For this lesson, we'll continue with vulnerable and outdated components, and then we'll move slowly to identification and authentication failure. I think that will be all for this episode. And then I'll just briefly explain the remaining parts of the Top 10 and wrap up the series on OWASP Top 10. So, stay tuned. So like I said, we'll be dealing with vulnerable and outdated components.

And lastly, I'll be looking into identification and authentication failure. And I will also explain the few other parts, even though we're not going into their labs, and wrap up the series with this episode. So I will be sharing my screen. So I'm sharing my screen from here. As you can see, we have gone through the labs for, you know, broken access control, geographic failure, injection, insecure design, and security misconfiguration. Now we will go into the lab of vulnerable and outdated components. If you have been following my channel, you don't understand what vulnerable and outdated components really means.

So it means that you may be on your application, you have a part of it, or all of it that have been outdated, that you have an update version, but you have not really updated, you know, the application or, you know, whatever it is, and it's not vulnerable. So for example, you know, your company did not update the award press for a few years. And when you look at, you know, using a tool like WordPress scan, we see that the version is 4.6 and it reviews and, you know, quick research would review that 4.6 is vulnerable to unauthenticated RCE, remote code execution exploits.

So there is a database that you can use to check these, you know, exploits. I will be showing that database when we get into the lab, but this is just an example to show you that maybe a company is using a particular application that if not updated for a long period of time, and then this application is now vulnerable, which would make it prone to attack, you know, from attackers. So we have read this part. Now let's go into the, what the exploits looks like. As you can see from the screen that, you know, we're trying to find an exploit.

This is the name of the application. This is the version. This is software. This is the version. And so we're trying to look for whether this is vulnerable. So the first thing we want to do is to access to start our machine. Once we start our machine, I'll be able to start the attack box and then I would quickly go back to the exploit. So now we know, you know, we know what we're looking for. In some cases, we will just be provided with the software and the version or we run some commands to see the version.

As you can see in, in the previous labs, we did look for a version somewhere using a card slash ETC slash OS dash release to see the version. So in this case, we already have the software. We already have the version. So we'll be checking this exploit database to see if there's something on it. So and remember that we are in this lesson and in this expert, we have more focus on, you know, all authenticated remote code execution and something around remote code execution. So in this case, also we are looking for remote code execution.

Like you can see in the image, I'd like to show this exploit first before we then go into the lab that we are supposed to solve. So I'll be showing you how this exploit looks like. I'm just waiting for this machine to be up. And so from this exploit on this database, we can already download the Python documents that contains the exploits would have it in. Once we have it in and we correct some errors on it, we'll just run this command. And once we run the command, we'll be able to see that now, the exploit is visible.

And then we will use the same way to actually open up the exploit for our own lab also. But enough of talking and let's go to exploit database. So I'm just copying the link and then I'm using Firefox rather. Paste the link in and see how it looks like. So this is how the database looks like. Then we can use the name of the software to search. So sometimes when you are doing research about it to see whether an application is vulnerable, you could also check something like this for educational purpose only.

You could also check something like this just to see if there's something on exploit database. So because this is the one we are interested in, and this is the exploit itself, we can download it from here. So let's say we download the exploits. We'll see it downloaded. Now it's downloaded as a Python file. And we can now go into the terminal to run that command. So because it's a Python file, we can use Python to run the command on that file. You can see the name of the file is 47837.py.

So if we run it, it will come back with an error, an error that something is wrong that we need to comment out. Like you can see something is not defined. So we need to comment it out from the explanation here. You see this line needs to be commented. So because the line needs to be commented, we can just nano and go to the file again. Like I mentioned that you can use nano as an editor in previous lesson. So you can nano and go into the file.

As you can see, this is what they are referring to, the CV 2019. So you just need to scroll there and comment it out. And what does it mean to comment it out? Just had a nudge and you've commented it out. Now you need to save it. Control O, OK, and control exit, then you're back. So it's saved correctly now. And if you run it as Python, then add your host as you can see from the screen. Your local host is what you need to add in this case.

I did it even without adding the local host, to be honest. And here we go. So we have the result. Yeah, we have the result. And so because we have been able to achieve it with this example, we would then click complete because we don't need anything. Now we go into our lab. So in the lab, the access to navigate to this page. And now we open the... Now it's very simple. This we are explaining it, but it is normally added and this when you don't know what you're looking for.

Here we have an idea. We know that this application is vulnerable. We already know that it's a vulnerable application. Normally you should be testing to see if it's vulnerable. Well, in this case, you already have an idea that it's vulnerable. Now we need to check this on exploit database in relation to anything that has remote code execution. Remember, this is our focus mainly. This is our focus. So I would be using different keywords. You can use something like online bookstore. And I think when I decide to use online bookstore, I didn't see anything related.

So I decided to space out bookstore and then checking through to see if I can see anything related to remote code execution. This is where it is. From this point, this tick actually show that they verify this exploit. Times shows that it's yet to be verified. So we are good with this one because it's also verified. Even if it's not verified, I think a lot of people are working on the database. So we download this also as a file. Now, again, like we did initially, we'll go to our terminal.

We already know the name of the file. So we'll go to our terminal and we impute the name of the file. In case you don't know the name of the file, that's fine. You can always LS and try to see the name of the file. I showed you what LS means. So as you can see, we have two files. The first one was the one we initially used for the exploit. Now the second one is the one we just downloaded. So if you use the same command, let's see what this has to be okay.

So we need to put a URL of the website. Remember, I was trying to add the host at some point, but we didn't need it. Now we need to actually put this URL. I'll copy it. We need to actually add it to be able to access that exploit. So now we have it and it's asking whether we want to launch the shell. We say, yes, now we have an error. And because this room is actually not a very recent room. So I was having this around trying to see how to get by.

Then discover that we don't actually have to use just Python. Python 3 would work better actually. So I added 3 to this and then it's asking for yes or no. Of course it's yes. And then the shell is launched. So with this remote code execution means that you can just input code that would remotely execute itself. So in this case, they said we should look for the content of this file. This is a file that we can access through this shell. So they said we should look for the content.

Remember, I told you what cats can do. Cats can display things. Remember that I mentioned that cats can display things. Nano can edit things. So with cats, I can easily just go into that directory and see what is inside. And as you can see, I already have my flag. It's that simple. If it's a whole bunch of lot of things, then maybe you can also search through to see where your flag is. And as simple as that, you already have our flag. Now that lab is done.

And let's go to identification authentication failures. If you are again also following my lesson, you will have an idea what identification authentication failure means. You know, identification is you. Your username password authentication is OK. The system is checking does this user actually, you know, is this user actually a valid user? And then the last one authorization is OK. What can the user do? I had explained these three concepts before in the past. So authorization is, oh, can the user login? What else can they do? Can they make purchases?

Can they login as admin or not? If it's a no, then the authorization will fail. You know, that kind of thing. So there are three concepts, identification, authentication and authorization. So they were trying to, you know, explain different attacks that could occur in when there is a flaw in authentication mechanism. So we have the brute force attack, you know, use of big credentials. When by using common password, we have weak session cookie, we have attackers can actually steal your cookie and all of those. Now that's what the authentication mechanism is trying to explain.

So let's go into, you know, what it could mean when there is a failure. Now in real life, you would have to be checking for different things. Now this is a lab, a lab, a room lab that is already structured in a way. But if you're trying to check if an application or a website have identification, authentication failure, that means you would have to check for different things, just random things that you think might pass through, just to be sure, until you see that, oh, okay, there is a flaw in this application terrible.

So we are going to be using this, this website. I would be logging, I would, I would hide it through the browser and see. So this is what it looks like. It's just a built up and they said, learn about attacking authentication. Now I want to use it to attack authentication. They said try to register with Daryn as a username. So here by default, we see sign in, we see register, they say we should register with Daryn. So I would just come up with random stuff for the email and the password.

Let's say I want to use CVEX at GBI.i, whatever. And then I want to use a password that I think would be nice. And then what this, you know, it returns an error that the user already exists. Now this is not a very good way to return error. Like I mentioned initially that errors, error message have to be very, very generic in order for attackers not to pick information from there. From this, you know, information, we already know that Daryn actually exists on the platform. Now it exists, right?

Okay, let's try to register with as you can see with what they are asking of the space before Daryn to see if that goes well. So a space before Daryn, I'll just use another email, random email or something. Then I would also use a password, a password. No, not now. So space Daryn already, already start successfully. Now they say what is the flag that you can find in their accounts. So let's try to log in into space Daryn. And I would put the password that I created for it and see if we are able to log into the account.

It's so simple. We're able to log into the account. Now in this case, we shouldn't be able to access Daryn's account. Really, but we are able to because there is an authentication of the authentication failure, right? And if we use the same trick, if we use the same space trick to actually see if we can log into Arthur's account. So again, I'll go through the same thing, the exact same thing, log out and then try to register with Arthur's account. We can check that an account like that actually exists.

So I will just use a random email one more time. And then I'll fix a password here, just random password and see if this user already exists. Now the website told us that the user is already ready to start. So in that case, we can try to really start a space before the name and just put a random email again. And then random password, like I mentioned before. Sorry to show the password so that we can use it to log in. So random, now they've successfully ready start this.

Let's now log in with that account. So space, Arthur, then the password. Now we have a flag in Arthur's account and I will just copy it and then paste it here and submit. Let's see. Oh, we're ready, you know, finished that lab. They are very simple. Now we have, you know, three more, all of them vulnerabilities that I won't be going into. I'll just briefly explain them. Like I mentioned, when the series started, there is a software and data integrity failure. There is security login and monitoring failure.

And the last one is server side request forgery. So software and data integrity failure. You already know what integrity means. It means that, you know, a data is passing through unmodified. So when there is a failure, it means that it is actually modified. That's what the failure is actually trying to, you know, talk about. So, you know, they started also with what is integrity. So when you can access things and you can modify them, then there is a failure. So security login and monitoring failure. And this part is, you know, I mentioned in last class about threat modeling and that we are checking for repudiation.

So repudiation, you know, one of the core fundamentals of cyber security is non-repudiation. So it means that we make sure that the system operates in a way that nobody can actually deny that it performed an action. So when there is repudiation, when we're checking for repudiation in threats modeling, we are trying to see if a user can perform an action and there is no trail for it. So when there is a security login and monitoring failure, it means that an attacker can actually get into your system, perform different action without leaving a trail.

And they do it a lot. Get into your system, you know, don't leave a trail and they start to do C2C, like, you know, commander control in your system without leaving a trail. You know, that kind of thing. So that's when logging and monitoring failure, you know, actually happens. So there's no, the monitoring is not properly logging. All of the action they are performing, you know, the logging details may be to the same. So it's not properly, you know, getting all the information. So server side request forgery also is when an attacker is imputing a script that gets a resource from the server, something around that.

So I hope that this lesson has been very useful to somebody. And then see you next time.

---

## More in OWASP Top 10

- Previous: [🎯 OWASP Top 10 Explained with TryHackMe Labs🔐](2025-07-26-owasp-top-10-explained-with-tryhackme-labs.md)
- Next: [🔐Video Recap: OWASP Top 10, Nmap & Metasploit 🚀](2025-08-24-video-recap-owasp-top-10-nmap-metasploit.md)
