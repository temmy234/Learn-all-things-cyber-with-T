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

Hi everyone um welcome to another episode on learn on cyber with today I will take you through OAPS top 10 and um we'll go through the first five I would try my best to summarize the explanation and make it as simple as possible and then um I would be looking into my screen for the most part I won't be looking into the camera bear with me today and um stay tuned [Music] So we'll be going through all of the task on uh OAP's top 10 2021 which is like I think it's the latest or we have another one for this year. I think we have for every four years or thereabouts. So if you don't know a lot about it, if you browse top 10 vulnerabilities, you'll be able to see it is related to web application. So I'll be taking you through the task. We have 10 of them.

We will I'll try my best for us to do the first uh five for today. So let's go through the class one step at a time. So now uh what is the top 10 vulnerability that we have? We have broken access control. We have I'll be explaining each of this as we go through the classes.

We have cryptographic failure and for some of you that are familiar with cryptography ash and everything. I did a class on cryptography not long injection. This is something around command injection or SQL injection insecure design in a DevOps you know kind of life cycle or software development life cycle you remember I said is related to application security so web app so in um software development life cycle one of the first thing that happen is the design when there is an insecure design that can give room for that's Where this insecure design comes in security misconfiguration also um vulnerable and outdated component when your you know the component you have used to build your web app app rather is um is outdated you've not um upgraded it updated it and stuff like that. um identification authentication failure. You know what identification if you've been following my channel you would have an idea what identification and authentication means.

Software and data integrity failure. You know what integrity is when your data is transferred from a client to a server or from one person to the other without modification. Security logging and monitoring failure. you know for everything that is happening on the system there should be a log there should be monitoring when there is a failure then you're not able to see into whatever um a malicious person is performing on the system server side request forgery as I've explained in the past that we have client side we have server side normally a um the server part of the web app shouldn't be exposed when you have it exposed then there can be a request into that would put a malicious code into your application. So the room is designed for beginners with no um previous security knowledge.

So let's go through this one after the other. So uh we just say we have read through this part. So click complete and um now we can access the machine. One one good thing about triag platform is that you have a machine that you can use to work side by side while you're going through the learning. So you can start the machine here and once we start the machine you can then start the attack box.

So um that is done. As you can see the machine is starting up and we can click on complete that we have completed that part also. Now keep it closed. So the first one we said broken access control. What does broken access control really means?

In simple terms, broken access control just means that someone who shouldn't have access to a particular data information have access to it because the access control is broken. I would repeat that again. An authorized user having access to something. I'd explained access access control before in the past h where I mentioned that it should be based on less least privilege and it should be based on need to know and need to have and what does that mean? It just means that an authorized person should not have access to your data.

Say your bank app you are the only person that should have access to your bank application your balance and the rest. You know someone else who is not the owner of the account shouldn't. But if from the bank's um you know side uh the access control is broken and someone else will have access to your bank and you can take out your money. So that's what it means in simple terms and as you can see um they mention an example here in 2019 is very recent how that an attacker had um you know the frame for a YouTube video marked as private. So if you're trying to upload a video into YouTube and um as you're uploading you kept it as private normally nobody should have access to it except you and an attacker could you know was able to have access to it was able to have access to it and a researcher security researcher found this vulnerability.

So as you can see when um an access control is broken an unauthorized user would have access to it. So that's what broken access control mean and it's one of the first you know it's the first top 10's top 10 uh vulnerability that is associated with web application. Now let's go into um like the um answer when it comes to broken access control. Now they were trying to explain something here called insecure direct object reference. So direct object could be could be anything.

It could be a user. They they made the example here. So by object they mean it could be a file, it could be a user, it could be a bank account, it could be anything. And when uh the reference is insecure, then another person can have access to it. And they gave an example of you know this website with ID of this let's say a customer own this particular ID this ID and then because it's just once six times decided to try out two six times and you discover that you can also have access to the bank details of another person which is different from Jason this is Nick.

So this is a typical example of broken access control. We are going to try it out by ourself. Let's uh let's click on that we have read the ID. So in case you come across somebody asking you about ID, it means insecure direct object reference and object could be anything. Could be a user, it could be a bank account, it could be a file, could be anything really.

So they asked us to deploy a machine to deploy the machine. We've already done that here. and they ask us to go to this IP domains. You already know how IP works. DNS routes domains back to IP.

So, this is like saying you're seeing a domain. So, um let's impute this. You can remove this. So, they ask us to deploy the machine and go to this page. You're already on this page.

They ask us to log in with this account and this password. So that's exactly what I am going to do. Test 1 2 3 4. I hope it's working. Yes, it's quite slow.

So let's try to log in. Not now. Now we are logged in into this account. And from what from the example they gave us if you remember that we just decided to change someone ID here and then we saw that we could access somebody's account. Now the same way as you can see that this user have their ID as one.

So we can try our hands out and try to see because here they don't need us to do anything. They just need us to log in then. So we have completed this part. We have logged in. Now they said look at other users notes.

What is the flag? As you can see this, this is a note that people are writing, you know, things to buy from the store. Carrots, potato, cheese, and lots of chocolates. Right now, from this place, you can try to see other users and see what their load is. And there's no pattern to this.

You can try any number. You can try 15, you can try 20, but normally I would go to the next number. So as you can see this person's um you know note it's meeting with Sophie uh lunch at manise and this is like somebody's itinerary or something like that and um also we can go to you know we can try out three and see if we have access this one uh you're not supposed to see this note which means you're on the right track. Well, we saw the note. Number four, if you will try it out.

As you can see, somebody's new year resolution in 20122. Go to the gym for real. Uh write actual resolution for next year. So, we we could have access to people's notes that we shouldn't we should normally just have access to this one just this one with ID of one. Now there's an int here at five that do note ids start from one maybe go lower.

Now this int means that maybe we can try out zero right zero is also a number right and we tried out zero and here is the flag we are looking for. Look at all that's not what is the flag. This is the only place that we have found a flag and I'll try to copy the flag and put it here and submit and see if it's correct. And so it's correct. So what does this is just a way to show you how you know broken access control works and it works in a way that you know if if a user could put in other people's I you know ID and have access to the account then something is broken with the application something is definitely broken because normally you shouldn't see any other person's details or notes other than other than yours so they have completed broken access control and I hope uh you have learned something from this and then we move to cryptographic failure.

So what does cryptographic failure means? You know what cryptography means? you know ashing symmetric and asymmetric encryption it's like encrypting data file your password and what have you so that you can protect it from unauthorized user like you know everything we're doing in cyber security is just protecting protecting protecting protecting protecting your data protecting your files protecting your life yes and cyber security is also part of protecting human human life so as you can see from the explanation Um, if you have access to this account, it would be nice to use it. It's a lot of words, so I would not explain all of those. But, uh, let's use, for example, you have an email account that you're using.

You're communicating. So, when you go to your Gmail, you're communicating with an email server to to pull down your messages. That's what you see in your email account. You see you are the client, then you're communicating with an email server to you're communicating with with an email. So what you are seeing is client and what you are requesting information for is the server.

So um you're communicating with the email server. So in the um in the tunnel of that communication you expect that all your data is encrypted. Now there are also email provider like Gmail and when your email is just stored on their platform you also expect that it's encrypted and that's what we call you know encrypting data address. when you are pulling your email from the server which is between the client and the server it means that your you encryptting your data should be encrypted in transit. Now this is all about cryptography just to prevent man in the middle attacks by now if you're following my videos I expect you to know what man in the middle attack is.

So have we read this? I would click complete just not to waste a lot of time. Now we have supporting material for cryptographic failure and basically what the supporting material was trying to explain to us is about database you know uh what we use database for the common way to store large amount of data in a format easily accessible from many location is usually in database you know database engine usually follow SQL syntax and sometimes people use MySQL progress Maria DB and some other you know database is a management um system or something DBMS or something like that if I see it somewhere I'll show you. So um yeah so because of that uh the common and simplest format of a flat file database is usually SQL lit database and I'll explain you know this is usually installed with Linux. So we'll be using this at some point in the answer uh in in the practical aspects.

So that's just what they are explaining here how that you can use it on Linux and you can use it to see what is in your database in case you have access to a database which normally you shouldn't have access to as an end user you shouldn't. So that's what they have explained here how you can use it to get all the information including the ash of a password which I'd also show you where you can crack the ash. So if you if ash is visible to you and you can easily crack it then there's a problem. There's a cryptographic failure. And if you remember in one of my videos, I mentioned something like salting and peppering where people had random numbers to the end of a password just to make sure that even if you have a hold of the ash, you are still not able to get the plain text password.

So done with this part. Um I will quickly move to the second material and this second material is where they are talking about an online tool crackstation crackstation.net net which you can use to crack a password. Um ash password ash h it's usually good at cracking weak password. Uh when the password is strong you might need other tools other substated tool but like you know you know I mentioned SHA 256 sh 512 and MD5 ashes. So MD5 ashes are the ones that are quite weak and they are the ones where you have ash collision where there is the tendency for ash collision.

So this is how the crack station looks like. You just need to put the ash that you see and then you'll be able to see what the plain text is and we'll be using it in one of our questions. So yes, we already know what we are supposed to do. Now this is the challenge. Now it's time to put what we have learned into practice.

for this challenge connect to the web app. So I will just copy this and then try to connect to it. And we have a web application right and um let's use it to answer our question. So uh the first question is have a look around the web app. the developer have left themsel a note indicating that there is a sensitive data in a specific directory.

So um we'll just we can just look around. We have there's not much happening here. We have um this we have nothing more but if we want to see what the developer has left we are going to be looking into the source code. So let's take a look. Um sorry.

So let's uh take a look uh view the page source code. So as you can see from this source code it doesn't look like there is a note because when there is a note you would know they always um you know uh there's a sign that you have a note in your code uh because it's marked as a comment. So from this one, it doesn't look like there is a note actually. Uh but we we also saw something like login. Maybe we can check that one.

So here is the login page. We can also view the source code here. And yes, we have a note. As you see, they comment out the note. So uh the developer for to remove a particular sensitive directory.

So let's look for it. As you can see from the notes, you know the sign for the beginning of the directory is this uh forward slash backward slash. It's not backward forward slash. So now we have forward slash asset. Now I'm guessing this is the directory we are looking for.

But let's try to put it here and see if that is true. So basically it's true. Now they said navigate to that directory and you will find in question one. What files stand out likely to contain sensitive data? Now we have the access h assets right.

Let's go back to the homepage. There it is. And then put slash assets. So with slash assets we could normally you shouldn't have access. And then we could see that there is a database here.

And most likely databases are the one with the sensitive information like your username and your password and stuff like that. But let's copy it first and then impute it here and see if that's what we are looking for. Yes, exactly that's what we're looking for. Now using the supporting material to access the sensitive data. What is the password ash for the admin user?

Now remember these are the two supporting materials we have. We have one talking about SQL lit SQ lit and then we have the second one talking about the crack station don't forget. So let's go back to the challenge. It says use the supporting material. What is password?

So now that we know that the password will be present in the database. We can click on it. We downloaded the file for the database. But remember that we have to go into our terminal to be able to use that SQL lit which is uh here. So you know we have downloaded the file but let's check if we have the uh I want to make sure you can see the terminal.

So let's check if we can see what we have downloaded. And this is just a command to list everything that you have in uh the root. So as you can see you have this file that we just downloaded there. Now according to the explanation here we need to first of all if we check if we do file and this database let's see that's the first thing to do. So if we do file and the database which is web app db we'll be able to see you know some details about it.

It is a is an SQ lead database and all of that. So when we see that it's easy for us to use this SQL 3 just to pull the information in the database. So if we paste it in and then we do again uh the database we're able to pull the information in. And now we already pulled the information in. It's asking us what do we need?

So it's like you use a a a server to pull an information from a file and it's asking you okay so what what more information do you need from me? Now we can decide because okay I would slow down for a little bit. Now we from this part of and I would open what we have uh downloaded here. We have downloaded it here. Let me open it so that we can see what is inside.

Now from this um I'll pull it down a little bit. From this um database you can see that the the database have two tables. We have table for session and we have table for users. And as you can see the admin that was asked from us is in the table for users. Now we can go back once again and I would try to close this one because we don't really need it anymore.

I'll try to close it and uh also go back to the terminal. Now what do we need? We can pragmat the table information. You can pragmat what is in the table. As you can see that we already know the table where the admin belong to.

So and the name of the table is called users. So we can pragmat what is in users to see what is there. And as you can see you see the first uh colon contains the user ID. The second one contains the username. The third one contains the password.

And the fourth one I think maybe admin something. Not sure what what this last one mean. Now that we have seen what every colon in that table means, we can also try to select everything from that so that we can see if we can see the password hash for the admin. Remember the name of the table is called users not customer. You know the customer is just an example.

So but the table we observe from database if you remember is called user. So let's try to see what is inside. And as observed uh as you can see that we have user ID. This is this is user ID. We have the username.

We have the password and okay I think this last one is admin integer. So is this person an admin one? Is this person an admin one? Is this person an admin? Zero.

It means Alice is not an admin. Bob is an admin. Of course admin is an admin. Now from here we can tell that this is the admin password ash and we are going to quickly copy that. I will close this supporting material up.

And then they ask us use the supporting material to what is the password ash of the admin user and I will paste it here. That's exactly what they asked. They said crack the ash. What is the admin plain text password? Like I initially told you.

I told you that um the the um page that you can use to crack up um this weak passwords as you can remember that they said they are usually like with MD5 ash is crackstation.net net. You can access it. It's free. H we can paste. You can try to paste the ash there at last.

Then we can crack. So here is the cracked uh version of the password. And this is the results. That means this is the plain text password for the admin. And then we copy paste it here and then submit.

Yes. And then we were asked to actually log in as the admin. Don't forget we need to to login we need to go back to that uh to the original place which is which which is which is here. Here yes. Yes.

Admin login. Now we have our flag and this is our flag. So um now we can click on submit and I hope it works. So we have done cryptographic failure challenge. Um so the what is the next one?

Injection. I would stop at this point and this is because I'm looking at the time and I've already used 28 minutes to explain just one to eight task. I don't want the video to be too long. I would stop and then we continue for the next episode. So see you next time.

Bye. [Music]

---

## More in OWASP Top 10

- Next: [🎯 OWASP Top 10 Explained with TryHackMe Labs🔐](2025-07-26-owasp-top-10-explained-with-tryhackme-labs.md)
