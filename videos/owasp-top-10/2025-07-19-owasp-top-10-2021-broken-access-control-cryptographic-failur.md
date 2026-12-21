---
title: "🔐 OWASP Top 10 2021: Broken Access Control & Cryptographic Failures Explained! 🔐"
date: 2025-07-19
video_id: oqeKmWrxYxg
url: https://www.youtube.com/watch?v=oqeKmWrxYxg
series: "OWASP Top 10"
tags: []
---

[Home](../../) | [All OWASP Top 10 videos](./)

# 🔐 OWASP Top 10 2021: Broken Access Control & Cryptographic Failures Explained! 🔐

**Series:** OWASP Top 10 &nbsp; **Published:** 2025-07-19

[![Video thumbnail](https://img.youtube.com/vi/oqeKmWrxYxg/hqdefault.jpg)](https://www.youtube.com/watch?v=oqeKmWrxYxg)

[Watch on YouTube](https://www.youtube.com/watch?v=oqeKmWrxYxg)

## Description

In this video, we break down two of the most critical security risks from the OWASP Top 10 2021 list — Broken Access Control and Cryptographic Failures. These vulnerabilities are responsible for a large portion of modern web application breaches and can expose sensitive data or allow attackers to bypass critical system protections.  
  
✅ What you'll learn:  
Real-world examples of Broken Access Control exploits  
How poor cryptography leads to serious security gaps  
  
Whether you're a student, developer, or security enthusiast, this video will help you understand why these issues are so dangerous — and how to defend against them!  
  
📌 Don't forget to like, share, and subscribe for more cybersecurity content and OWASP breakdowns!  
  
#OWASPTop10 #BrokenAccessControl #CryptographicFailure #CyberSecurity #WebSecurity #Infosec #ApplicationSecurity #OWASP2021 #SecurityAwareness #tryhackme

## Transcript

Hi, everyone. Welcome to another episode of Learn on T-Cybersecurity. Today, I will take you through OWASP Top 10. And we'll go through the first five. I will try my best to summarize the explanation and make it as simple as possible. And then I will be looking into my screen for the most part. I will be looking into the camera bear with me today. And then stay tuned. So we'll be going through all of the tasks on OWASP Top 10 2021, which is like, I think it's the latest or we have another one for this year.

I think we have for every four years or thereabouts. So if you don't know a lot about it, if you browse OWASP Top 10 vulnerabilities, you'll be able to see it is related to web application. So I'll be taking you through the tasks. There are 10 of them. I'll try my best for us to do the first five for today. So let's go through the class one step at a time. So now, what is the top 10 vulnerabilities that we have? We have broken access control. I'll be explaining each of this as we go through the classes.

We have cryptographic failure. For some of you that are familiar with cryptography, I did a class on cryptography not long injection. This is something around command injection or SQL injection. Insecure design in DevOps kind of lifecycle or software development lifecycle. Remember I said it's related to application security. So web app. So in software development lifecycle, one of the first thing that happened is the design, when there is an insecure design that can give room for brave reason, that's where this insecure design comes in. Security misconfiguration also.

Vulnerable and outdated components when you're, you know, the components you have used to build your web app, app rather is outdated. You've not upgraded it or dated it and stuff like that. Identification and identification failure. You know what identification if you've been following my channel, you would have an idea what's identification and authentication means. Software and data integrity failure. You know what integrity is when your data is transferred from a client to a server or from one person to the other without modification. Security login and monitoring failure.

You know, for everything that is happening on the system, there should be a log, there should be monitoring. When there is a failure, then you're not able to see into whatever a malicious person is performing on the system. Server side request forgery. As I've explained in the past that we have client side, we have server side. Normally the server part of the web app shouldn't be exposed. When you have it exposed, then there can be a request into it to put a malicious code into your application.

So the room is designed for beginners with no previous security knowledge. So let's go through this one after the other. So we just say we have read through this part to complete. And now we can access the machine. One good thing about Tri-Army platform is that you have a machine that you can use to work side by side while you're going through the learning. So you can start the machine here. Once we start the machine, you can then start the attack box. So that is done. As you can see, the machine is starting up.

And we can click on complete that we have completed that part also. Now, keep it closed. So the first one is a broken access control. What does broken access control really means? In simple terms, broken access control just means that someone who shouldn't have access to a particular data information have access to it because the access control is broken. I would repeat that again and authorize user having access to something had explained access control before in the past where I mentioned that it should be based on list privilege and it should be based on need to know and need to have.

And what does that mean? It just means that an authorized person should not have access to your data. Say your bank app, you are the only person that should have access to your bank application, know your balance and the rest. You know, someone else who is not, you know, they are considered. But if from the bank's, you know, side, the access control is broken. And someone else will have access to your bank and they can take out your money. So that's what it means in simple terms.

And as you can see, they mentioned an example here in 2019 is very recent. How did an attacker had, you know, the frame for a YouTube video marked as private. So if you're trying to upload a video into YouTube and as you're uploading, you kept it as private. Normally nobody should have access to it except you. And an attacker could, you know, was able to have access to it. I was able to have access to it. And a researcher, a security researcher found his vulnerability. So as you can see, when an access control is broken, an authorized user would have access to it.

So that's what broken access control means. And it's one of the first, you know, is the first top 10, who have stopped vulnerability that is associated with web application. Now, let's go into like the Manson when it comes to broken access control. Now, they were trying to explain something here called insecure direct object to reference. So direct object could be, could be anything. It could be a user, they made the example. So by objects, they mean it could be a file, could be a user, could be a bank account.

It could be anything. And when the reference is insecure, then another person can have access to it. And they gave an example of, you know, this website with ID of this. Let's say a customer owns this particular ID, this ID. And then because it's just once, six times, decides to try out two, six times. And you discover that it can also have access to the bank details of another person, which is different from Jason. This is Nick. So this is a different example of broken access control.

We are going to try it out by ourselves. Let's, let's click on that. We have read the idea. So in case you come across somebody asking about idea, it means insecure direct object to reference and objects could be anything. It could be a user. It could be a bank account. It could be a file. Could be anything really. So they asked us to deploy a machine to deploy the machine. We've already done that here. And they asked us to go to these IP domains. You already know how IP works.

DNS rounds domains back to IP. So this is like saying you're seeing a domain. So let's impute this. We can remove this actually. So they asked us to deploy the machine and go to this page. You already have this page. They asked us to log in with this account and this password. So that's exactly what I am going to do. Test one, two, three, four. It's working. Yes. It's quite slow. So let's try to log in. Not now. Now we are logged in into this account. And from what, from the example they gave us, if you remember that we just decided to change someone ID here.

And then we saw that we could access somebody's account. Now the same way. As you can see that this user have their ID as one. So we can try our hands out and try to see because here they don't need us to do anything. They don't need us to log in then. So we have completed this part. We have logged in. Now they said look at other users' notes. What is the flag? As you can see this, this is a note that people are writing. You know, things to buy from the store, carrots, potatoes, cheese and lots of chocolates, right?

Now from this place, we can try to see other users and see what their notes is. And there is no pattern to this. You can try any number. You can try 15, you can try 20. But normally I would go to the next number. So as you can see this person's notes, it's meeting with Sophie, lunch at Manez. This is like somebody's itinerary or something like that. And also we can go to, you know, we can try out three and see if we have access. This one, you're not supposed to see this note, which means you're on the right track.

Well, we saw the note. Number four, if we would try it out, if you can see somebody's new year resolution in 2022, go to the gym for real. Write actual resolution for next year. So we could have access to people's notes that we shouldn't. We should normally just have access to this one, just this one with ID of one. Now, there's an int here at five that do not IDs start from one, maybe go lower. Now this int means that maybe we can try out zero, right?

Zero is also a number, right? And we tried out zero. And here is the flag we are looking for. Look at all those notes. What is the flag? This is the only place that we have found a flag. And I'll try to copy the flag and put it here. And submit and see if it's correct. And so it's correct. So what does, this is just a way to show you how, you know, broken access control works. It works in a way that, you know, if, if a user could put in other people's ID and have access to the account, then something is broken with the application.

Something is definitely broken because normally you shouldn't see any other person's details or notes other than, other than yours. So we have completed broken access control. And I hope you have learned something from this. And then we move to cryptographic failure. So what does cryptographic failure means? You know what cryptography means? You know, ashen, symmetric and asymmetric encryption. It's like encrypting data file, your password and what have you so that you can protect it from unauthorized user. Like, you know, everything we do in cybersecurity is just protecting, protecting, protecting, protecting, protecting your data, protecting your files, protecting your life.

Yes. And cybersecurity is also part of protecting humans, human life. So as you can see from the explanation, if you have access to this account, it would be nice to use it. It's a lot of words, so I would not explain all of those. But let's use, for example, you have an email account that you're using, you're communicating. So when you go to your Gmail, you're communicating with an email server to pull down your messages. That's what you see in your email account. You see, you are declined.

Then you're communicating with an email server to you're communicating with an email. So what you're seeing is client and what you are requesting information for is the server. So you're communicating with the email server. So in the, in the tunnel of that communication, you expect that all your data is encrypted. Now there are also email provider like Gmail. And when your email is just forward on their platform, you also expect that it's encrypted. And that's what we call, you know, encrypting data at rest. When you are pulling your email from the server, which is between the client and the server, it means that your, your encrypting, your data should be encrypted in transit.

Now this is all about cryptography, just to prevent money in the middle attacks. By now, if you're following my videos, expect you to know what money in the middle attack is. So have we read this? I would click complete. You just not to waste a lot of time. Now we have supporting material for cryptographic failure. And basically what the supporting material was trying to explain to us is about database, you know, what we use database for. The common way to store a lot of data in a format easily accessible from many locations, usually in database, you know, database engine, usually follow SQL syntax.

And sometimes people use my SQL, Pro's Grants SQL, MariaDB and some other, you know, database management system or something. DBMS or something like that. I see it somewhere actually. So, yeah. So because of that, the common and simplest formats of a flat file database is usually SQL, it's database and I understand, you know, this is usually installed with Linux. So we'll be using this at some point in the answer in the practical aspects. So that's just what they are explaining here. How that you can use it on Linux and you can use it to see what is in your database in case you have access to a database which normally you shouldn't have access to as an end user, you shouldn't.

So that's what they have explained here, how you can use it to get all the information including the hash of a password, which I don't just show you where you can crack the hash. So if hash is visible to you and you can easily crack it, then there's a problem, there's a cryptographic failure and if you remember one of my videos, I mentioned something like salting and peppery where people had random numbers to the end of a password just to make sure that even if you have a hold of the hash, you are still not able to get the plain text password.

So, done with this part, I will quickly move to the second material and this second material is where they are talking about an online tool, crackstation, crackstation.net, which you can use to crack a password hash. It's usually good as cracking big password. When the password is strong, you might need other tools, other substituted tools. Like you know, I mentioned SHA-256, SHA-512 and MD5 ashes. So MD5 ashes are the ones that are quite weak and they are the ones where you have hash collision, where there is a tendency for hash collision.

So this is how the crackstation looks like. You just need to put the hash that you see and then you'll be able to connect one of our questions. So yes, we already know what we are supposed to do. Now this is the challenge. Now it's time to put what we have learned into practice. For this challenge, connect to the web app. So I will just copy this and then try to connect to it. And we have a web application, right? And let's use it to answer our questions.

So the first question is have a look around the web app. The developer have left themselves a note indicating that there is a sensitive data in a specific directory. So we can just look around. We have, there's not much happening here. We have this. We have nothing more. But if you want to see what the developer has left, you are going to be looking around. So let's take a look. So let's take a look. View the page source code. So as you can see from the source code, it doesn't look like there is a note because when there is a note you will know.

There's a sign that you have a note in your code because it's marked as a comment. So from this one, it doesn't look like there is a note actually. But we also saw something like login. Maybe we can check that one. So here is the login page. We can also view the source code here and yes, we have a note. As you see, they comment out the note. So developer forward to remove a password sensitive directory. So let's look for it. As you can see from the notes, you know the sign for the beginning of the directory is this forward slash backward slash.

So now we have forward slash assets. Now I'm guessing this is the directory we are looking for but let's try to put it here and see if that is true. So basically it's true. Now they said navigate to that directory and you will find in question one what file standard likely to contain sensitive data. Now we have the access assets, right? Let's go back to the home page. There it is and then put slash assets. So we slash assets. We could normally you shouldn't have access and then we could see that there is a database here and it looks like the database is the one with the sensitive information like your username and password and stuff like that.

But let's copy it first and then impute it here and see if that's what we are looking for. Yes, exactly that's what we are looking for. Now using the supporting material to access the sensitive data what is password hash for the admin user. Now remember these are the two supporting materials we have. We have one talking about SQL and then we have the second one talking about the crack station. Don't forget. So let's go back to the challenge. It says use the supporting material what is password. So now that we know that the password will be present in the database we can click on it. We downloaded the file for the database but remember that we have to go into our terminal to be able to use that SQL list which is here. So you know we have downloaded the file but let's check if we have the let's make sure you can see the terminal.

So let's check if we can see what we have downloaded and this is just a command to list everything that you have in the root. So as you can see you have this file that we just downloaded there. Now according to the explanation here we need to first of all if we check, if we do file and this database let's see that's the first thing to do. So if we do file and the database which is web app.db

we'll be able to see some details about it. It is an SQL list database and all of that. So when we see that it's easy for us to use this SQL list 3 just to pull the information in the database. So if we paste it in and then we do again the database be able to pull the information in. Now we already pulled the information in. It's asking us what do we need. So it's like you use a server to pull an information from a file and it's asking you okay so what more information do you need from me.

Now we can decide because okay I would slow down for a little bit. Now we from this part of and I would open what we have downloaded here let me open it so that we can see what is inside. Now from this I'll pull it down a little bit from this database you can see that the database have two tables we have table for session and we have table for users and as you can see the admin that was asked from us is in the table for users.

Now we can go back once again and I would try to close this one because we don't we need it anymore I'll try to close it and I would also go back to the terminal. Now what do we need? We can pragma the table information. We can pragma what is in the table. As you can see that we already know the table where the admin belong to. So and the name of the table is called users. So we can pragma what is in users to see what is there and as you can see you see the first column contains user ID. The second one contains the username. The third one contains the password. The fourth one maybe admin something not sure what this last one means.

Now, now that we have seen what every colon in that table means, we can also try to select everything from that so that we can see if we can see the password hash for the admin. Remember the name of the table is called users not customers. The customer is just an example but the table we observe from database if you remember is called users. So let's try to see what is inside and as observed as you can see that we have user ID this is user ID we have the username we have the password and okay I think this last one is admin integer. So is this person an admin one? Is this person an admin one?

Is this person an admin zero? It means Alice is not an admin, Bob is an admin, of course admin is an admin. Now from here we can tell that this is the admin password hash and we are going to quickly copy that I will close this supporting material up and then the access use the supporting material. What is the password hash of the admin user and I will paste it here that's exactly what they asked for they said crack the hash what is the admin plain text password like I initially told you I told you that the page that you can use to crack up this weak passwords as you can remember they said they are usually like with md5 hash is crackstation.net we can access it it's free we can try to paste the hash there at last then we can crack so here is the cracked version of the password and this is the results that means this is the plain text password for the admin and then we copy paste it here and then submit yes and then we were asked to actually login as the admin don't forget we need to to login we need to go back to that to the original place which is which is which is here yes admin login now we have our flag and this is our flag

so now we can click on submit and I hope it works so we have drawn cryptographic failure challenge so what is the next one injection I would stop at this point and this is because I am looking at the time and I really used 28 minutes to explain just one to eight task I don't want the video to be too long I would stop and then we continue for the next episode so see you next time well

---

## More in OWASP Top 10

- Next: [🎯 OWASP Top 10 Explained with TryHackMe Labs🔐](2025-07-26-owasp-top-10-explained-with-tryhackme-labs.md)
