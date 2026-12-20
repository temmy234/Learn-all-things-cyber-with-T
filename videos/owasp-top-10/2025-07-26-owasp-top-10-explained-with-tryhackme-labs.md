---
title: "🎯 OWASP Top 10 Explained with TryHackMe Labs🔐"
date: 2025-07-26
video_id: dBwk96dT1RI
url: https://www.youtube.com/watch?v=dBwk96dT1RI
series: "OWASP Top 10"
tags: []
---

[Home](../../) | [All OWASP Top 10 videos](./)

# 🎯 OWASP Top 10 Explained with TryHackMe Labs🔐

**Series:** OWASP Top 10 &nbsp; **Published:** 2025-07-26

[![Video thumbnail](https://img.youtube.com/vi/dBwk96dT1RI/hqdefault.jpg)](https://www.youtube.com/watch?v=dBwk96dT1RI)

[Watch on YouTube](https://www.youtube.com/watch?v=dBwk96dT1RI)

## Description

Injection | Insecure Design | Security Misconfiguration  
  
Are you trying to level up your web application security skills? In this video, we break down three major vulnerabilities from the OWASP Top 10 using hands-on TryHackMe labs:  
  
✅ Injections – Learn how SQL and command injection vulnerabilities work, and how attackers exploit them.  
✅ Insecure Design – Understand what poor security design looks like and how to identify design flaws before they become serious issues.  
✅ Security Misconfiguration – See real-world examples of insecure default settings, exposed services, and poor access control—and how to fix them.  
  
🔧 Tools & Topics Covered:  
  
TryHackMe walkthroughs  
Practical exploitation demos  
Remediation tips and best practices  
  
💡 Whether you're a beginner or brushing up for interviews or certifications like OSCP, CEH, or Security+, this video offers real-world insights into how these vulnerabilities are discovered and secured.  
  
📚 TryHackMe Rooms Used:  
OWASP Top 10  
Injection  
Insecure Design  
Security Misconfiguration  
  
👍 Don't forget to like, subscribe, and hit the 🔔 for more cybersecurity content! #OWASP #TryHackMe #WebSecurity #BurpSuite #CyberSecurity #InfoSec #Injection #SecurityMisconfiguration #InsecureDesign #EthicalHacking #bugbounty

## Chapters

- [00:00:00](https://www.youtube.com/watch?v=dBwk96dT1RI&t=0s) Introduction to OWASP top 10
- [00:01:21](https://www.youtube.com/watch?v=dBwk96dT1RI&t=81s) Understanding injection
- [00:04:11](https://www.youtube.com/watch?v=dBwk96dT1RI&t=251s) Command injection lab
- [00:08:28](https://www.youtube.com/watch?v=dBwk96dT1RI&t=508s) Command injection exploitation
- [00:18:46](https://www.youtube.com/watch?v=dBwk96dT1RI&t=1126s) Insecure design explained
- [00:23:12](https://www.youtube.com/watch?v=dBwk96dT1RI&t=1392s) Insecure design lab
- [00:26:46](https://www.youtube.com/watch?v=dBwk96dT1RI&t=1606s) Security misconfiguration lab

## Transcript

Today we'll be moving further on OAPS top 10 and last week we talked about broken access control. We talked about cryptographic failure when we did some you know simple labs on them. Today I'll continue with uh injections insecure design and security misconfiguration. I'll try my best to wrap up the remaining parts um in two episodes so that we can move on to other topics. [Music] So as I uh mentioned um we'll be going through the OAPS top 10 the continuation from broken access control and cryptography failure like we did last week.

So this week we'll continue with injection like I mentioned we would go through the lab for injection. will go through the lab for insecure design and security is configuration. For this week, I will try my best to make it as simple as possible. It might be a little um you know kind of midlevel for people who are not very familiar with uh Linux command but is still very simple as simple as possible. I'll break it down.

I'll um take away the difficult part and explain it properly. So let's uh first of all start with what is injection? You know I like to um compare simple English with um cyber security terminology. So injection is like you're injecting into something really. Injections are very common with applications.

They are flaws in application. It could come in form of command injection. It come in form of SQL injection. We all know what SQL is. It's related to database.

It's related to queries. So when an attacker could find a flaw or a vulnerability where they can have an impute into whatever could be your URL, it could be something that requests something from your server, resource from your server. So that's what generally what injection is about and as you can see it's like a user controlled impute what a user have uh control over they can pass in an SQL query into it and thereby manipulating the outcome it could come in form of commands also which is user MP passed into system command. Now if we are talking about vulnerability how then can you control this by doing an allowed list and I'll explain this a little further. So allowed list would mean that if I say um for example you have a username and you have a password.

Now I know that you've logged in in some cases before where the system would tell you oh uh you need a special character or whatever you have imputed would not go through. Now I'll use example of my surname I have a surname that isated really. So sometimes on some platform when I put my surname with I if I get something back some sometimes mostly in airlines I get I get you know an error back saying that I've imputed a character that they don't recognize and that's that's because they have something called impute validation. I won't go into details, but I what I'm trying to say with allowed list is that a developer could develop or build or have in their code a list of what is allowed and in this way you're trying to prevent this attack called injection because if you have what is not allowed then if an attacker is trying to put an unallowed impute into whatever into a script into a URL then the system the application would reject it and these are one of the ways to guide against you know um injection. I I just wanted to put that out there.

And also there's something called stripping impute. So stripping impute is like when there is a dangerous character imputed they are removed before processing. So you it doesn't get processed they are removed because they already have recognized them as a dangerous character while building the application. So now for this part we have completed it. So I'd explain a little bit about this command injection.

Like I mentioned before, it could be a serverside you know kind of code on a website making a call for a function into a server console which shouldn't be because um a user shouldn't be able to a user an attacker should not be able to have you know to have a say over what you know happens in the server. Right now they gave an example. This example might be a little high level for beginners but I will try my best to explain it. Now this is a code a simple code a code example of okay I I'll just go a little further just to let you know what it called me. So now what all of these means they are called parameters when it comes to application these ones in in double quotes they are called parameters.

So now for the first code, the first code is checking if the parameter money is set. Now if it is then the variable get passed into the impute. So here it is checking if it's set. If it sets then it's passed into as an impute into an impute field. Now if C is also set as a parameter and this is for people who are very familiar with with codes and all the rest then it get passed also into the impute field.

Now the last part of the code is called pass through. So in this form of code what they are trying to show us as in what triacme is trying to portray is that this is left without impute validation. So when it is left without impute validation then anything can be passed in the place of these two. So that's the vulnerability when you leave your code open-ended. So like I mentioned that I had had issues with airline before trying to impute my surname.

So if they had left it open-ended without adding you know some kind of what is allowed then I'll be able to just freely put my you know surname put a double if I want put a dollar sign which shouldn't be in people's surname right I should be able to do that but because they have impute validation they have stated what they want in the allow list then I'm not able to so that's what this little code is just showing here that there's no impute validation so you can enter in anything like you see that the pass through form function simply execute a command in the operating system console. It calls for a command server side and and because it does call for a command um we can try adding additional command by simple tricks. So eventually this is what we'll be using for our lab eventually when I start the machine. So they're also showing us you know a little bit of how to exploit some of this command using something like who am I. So who am I just shows you the user like the username you have who are you on that box as you can see from the screen J at you know attack box.

Now when you use the command who am I h for people who are very familiar with this command line it just shows you that you know and because you are using echo so echoes all this word out and then impute who am I inside of it which is my username is Jenjo echo command just display what you want it to display for example everything in this double quotes comes out if you echo hello world it comes out as hello world that's what echo means and then who am I is showing you who are you as the user at that point which username are you using if on your system you have username for yourself for your sister if you're using a username at the point for yourself on the attack box then it displays your own username so that's who am I there are different commands to use and eventually I'll be taking you through fundamental Linux command and with that this this particular lesson will make more sense but at eye level I I feel when we go through the lab we'll be able to you know understand better what all of this you know means. Now I'll start up the I'll start up the machine and then we would go into what the uh you know task looks like. We've gone through this uh this little code. These are few commands you can use you know to check if config will show you you know if config or IP address and all of that. Now we'll go through the command uh the the labs and we'll be able to see what we can do with um what we can do with the lab and I'll explain it step by step.

We'll see from there. Let me start the attack box. This is how we're able to see the machine. So now let's go back. Once the machine start we'll be able to see the you know the IP because we are supposed to navigate to that IP and exploit the server.

So what we are trying to do is to exploit this line of code to pass in other things so that we can see other information that we normally shouldn't be able to see. So once we pass other line of you know commands into the box into this box we'll be able to see different information. Normally as you can see from their display they passed in triacme into it and triacme was able to display instead of as opposed to what was here. Okay. This part could be the cow and then this part would be you know display what you have on this screen and because anything can be passed into it.

As you can see the cow was here as default cow we have different types of you know cow that you can choose from. Now the header what would be displayed can be changed instead of impute validation holding it down here. It has that vulnerability where you can pass in everything. I hope I hope I've been able to you know to do justice to it a little bit. I know this can be a bit tricky for somebody who is an absolute beginner but if you follow the lab you'll be able to you know to bring together what I'm trying to explain and you know what we have in the lab.

I hope it makes sense to you eventually. So let's go into it. We have our IP which we believe you know IP domains like I explained and by now you should already know how that works. So we have as you can see we have a display from the IP um in the attack machine and now so as we said before that this is something that we can pass in anything because of the vulnerability attached. So let's just play around with it and see what is this.

As you can see this is empty. This is a default cow. We can decide to change it to a smaller cow or something. Okay. We couldn't I mean I think I tried it before.

Can't remember if I have or maybe I need to enter something here. Okay, I'll just try to enter something here and see. Yes, I think if you enter something then you get to change the type of cow you can choose from blah blah blah. So now because we know that we can actually run a command here because it has vulnerability because the impute is not validated. So they're asking us what is the strange text file in the website root directory.

We are not supposed to see it normally. And if you want to see what is in the root directory, like I said that I'll be teaching fundamental Linux command eventually. But um one of the commands to use when you want to display things is ls. So because we are running it as a command of course we have you know dollar sign with it and we can we can see if it displays what we want to be able to see. As you can see, yes, the cow is displayed, but we're able to get something from the root directory of the website, which we are not normally supposed to be able to get.

You're not supposed to have access to this part of the application. Now, um it says what strange text file. As you know, text file ends with txt. So, we'll just copy this. Bring it back.

Bring it back here. and let's see if it works. So um as you can see that because the impute is not validated here they are able to enter in triac mode and then it displays on top of the c and this is because the application when building the application it was not the imped was not validated so you can run in anything that is supposed to be user controlled to access server information. Now they're also asking us how many nonroot non-service non demon users are there. So in this case it's a little tricky.

It's not uh simple but because I have an idea of what a standard user should look like. So we use a particular command. We have a file that often display you know what type of users we have. The file is /c/p pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass pass W w W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W Wd password. So now we run the command and whenever you want to display something in Linux, you usually use cat.

Whenever you want to go into the editor in Linux, you can use Vim, you can use Nano and these are the little command that I said I would um you know teach as Linux fundamentals. So let's also try to run the command. So let's say cut /c / password. So um as you can see this and then we are able to see users uh you know root users whatever and they're asking us nonroot users. So if we go through all of these users that we have, we'll be able to see that there is no nonroot user like standard user.

So opposite of nonroot user is normal standard user. Now there are few things to identify standard users. First of them is the user ID of a standard user begins with 1,000. It's nothing less. And as you can see all the numbers here, there's nothing you know less than, you know, more than 1,000 here.

As you can see, the last one is 100. You know, there's nothing less than 1,000. That's one of the ways to identify which ones are, you know, root root um standard user. Sorry. That's how to identify.

And the other part to identify is that the sin has slash no login. So I would show you from here when I try to use find no login. So if we try to look for you know SB no login as you can see we have so many SB no login and that means that they are root users they are not standard users they are not normal users so from all of the display users that we have I think the default one is that none of the standard user has a user ID of less than 1,000 I think that is simple enough for you to be able to identify standard user so in In this case, the answer is zero because none of these users have user ID greater than 1,000. And that works. Now, they're also asking us what user is running in the application.

And at the beginning of the lesson, I mentioned something called who am I. So, if you want to know who you are, you just need to type in who am I. Is that command is quite simple. So, who am I like to see who you are logged in as. And when you click on who am I, you see it's Apache.

So the answer here is Apache. You are logged in as an Apache user. As you know, initially when I ran this command, you could see the number of the users that we have. And at the end you would discover that we have a user called Apache. So with a user ID I think of 100 I think to 101 something like that.

But one of these is the user ID. One of these is a default placeholder for password. That's how it's been read. Now they say what is the user shell set as? And as you already know the user shell is set as sin.

We've seen what hbin is. We've seen what sbin is from the initial display. So this is what um is set at. And they're also asking what version of app alpine Linux is running. So if you want to know the version of Alpine Linux rather that is running is usually um a command line with cat I think OS release something like that not I'm not like sure I need to check like to double check or slashetc OS release or something like that.

Yeah. So, that didn't work. One moment slashetc /os release. Okay. So, it's etc release.

That's the directory that leads to it. So, we see the appine, but they're asking us for the version. So, the version is 3 3.16.0. [Music] zero. That's the version.

So, we can submit and see. And yes, we just finished the injection lab. And I hope this makes sense to somebody. Now, let's go to the next one. Insecure design.

Now, insecure, I'll explain a little bit about insecure design. So in a CI/CD pipeline for developers uh you know when you incorporate security into development which we refer as a dev sec. So how the process works is that there is a design phase there is a a a coding phase build deployment you know before you push it to the guys in operation. Once you deploy they start to monitor and then you know continuous whatever development you know start to monitor and rest. So now the first step in the CI/CD pipeline is design.

So you first of all you are doing design. You're doing a data um you know flow diagram. You're doing the threat modeling. This is the first place you're looking at the entry point the exit point of the application you're trying to build. And this is why this vulnerability is also very important because this kind of vulnerability when it happens you have to build that part from scratch up and I'll show you you know from from this triacme lab.

So this is a vulnerability that is inherent to the architecture how the application is being built is not based on configuration or what you have imputed down the line is the built form. So now they explained to us how that a while ago Instagram had such vulnerability. So how it work with Instagram is that when you forget h when you want to reset a forgotten password now they send you a six uh digit code to your mobile phone and there's something called rate limiting. So when they send you this uh six code normally you have they they place it at 250 before they block you out. So in this way they are trying to prevent an attacker you know so even if an attacker is trying to brute force this code because for a six code there's a number of time they can try random codes together you know all those probability and statistics now because there's a rate limiting of you know blockage after 250 attempt now what Instagram did not do is that they make sure that rate limited limiting is restricted to one IP So as you can see from the track me explanation it states that for a sixdigit code you know we have different possibility blah blah blah.

Now it is code per IP one IP. So if I'm trying it on my phone that has one IP so I can try 250 time before I'm blocked out. Now what they did not understand is that an attacker could use different IPs to make sure they get the right code. Now different IP what are we referring to? you were referring to like 4,000 IPs.

So you could wonder that okay 4,000 IP is a lot and it's not possible but with cloud you can always get it as you can see from the display you know random IP can try out the code and eventually get through to it. Now when this type of uh vulnerability happens at the beginning like I mentioned before that it will take you building that part of the architecture from ground up again and the best part is to avoid such vulnerability is to perform threat modeling which you know I'm not going to threat modeling but you know threat modeling is you're checking different things. So for example there's a part of threat modeling called stride. So that's tried is you're checking for spoofing, you're checking for um you know tampering, you're checking for information disclosure, you're checking from for reproduation. It means that can a user do something on the application and deny that they've done something on the application.

You're checking for ele um elevated privilege, you know, can they elevate their privilege from being a user to being an admin, you know, that kind of thing. That's what threads modeling is referring to. So it is better to perform a thread modeling at the beginning. get all your information right and design a proper um a proper application. That's why we are also advocating for ships left define and you know design a proper application where you have incorporated security from the beginning before you proceed or else you'd have to you know go back.

Now we have a practical example that uh we'll be using. This is the IP that I would be using and from this IP we were asked to do a simple task and the task says try to reset Joseph password. Keep in mind the method used by the site is to validate if you are indeed Joseph. Now we want to check if we can login as Joseph. We don't have Joseph password but we know Joseph is a user.

Right now these are one of the ways to check for you know whether we can spoof or we can tamper with information. So and this is for training purpose only like you already know. Now if you want to you know reset somebody's password the first thing you do is I forgot my password right we know the username. The username is Joseph. Username is Joseph.

So let's try now because when you want to reset your password, they ask you different random question. What's your dog's name? Where where's your first primary school or where where's your primary school? Or what's your mother's son's nephew name? Now we have three questions.

The simplest of the question is the one we should target which is what's your favorite color? It's easy to get people's favorite color is most simple thing because we have primary colors, we have secondary colors. I I doubt if somebody's favorite color will be creeping red or something like that. But you know, let's see. Favorite color.

He's a guy. Joseph is a guy. So the first thing that comes to my mind is blue. Let me check because men like blue color. So I would check.

Okay. Well, it's not working. Okay. So I would also try to check white. Some men like white colors.

I'll try to check white. Okay. White is also not working. Let's let's try green and see if we can pull Joseph password with green color if green is and yes we can as you can see. So we have Joseph password.

I will copy this password and then they ask us okay we have completed this part. They ask us what is the value of the flag in Joseph's account. So before that we need to log in first to Joseph account before we can pull the flag and already copy Joseph's um password as you can remember. So I'll log to Joseph's account and see not now. So we have a note in Joseph's account.

Try to see remember to move private file out of the server. Okay. No, I don't think we are able. Okay, this is the flag in it private. Nice.

So, we're able to see the flag. Then we copy the flag and paste it and let's see. Yes, it's a correct information. And so, we have gone through an insecure design. So what this insecure design is trying to show us is that when your design is not properly fixed, right?

Anybody could log in knowing who a user on that platform could be because you know your friends could be aware that you use spamic IBTC right or your friends could be aware that you use an access bank. They could go there, use your username, forget password, try so many questions and then try to retrieve your you know password if there is an insecure design. And this is why we advocate that security should be incorporated at every phase of development. So we are done with insecure design. Let's move on to security misconfiguration.

I'm trying to beat time. Sorry. So now um so security misconfiguration is a simple concept to understand. It just means that when security are supposed to be properly configured they are not right. you know, not configuring um security um having default accounts be without changing a password.

Like for example, I tell people when you get a router in your home, the first thing you want to do is to try to login and then change your password. I I know that I' I've said this to a couple of people and they're like, why do I need to change my password? Because the password default from your ISP, your provider might just be the password they give every other person. So it's easy for an attacker to just log in and then you know laterally move through all your devices. So you want to change default password.

You want to make sure that even error messages are very vague. Now because attackers can login put in wrong username or password to get an error. Now when they get an error you can also you know get information out of an error message. So you want to make sure that your error messages are not overly detailed. also it's part of security miscorporation when you have it overly detailed.

Now um you know they they cited an example that Patreon was hacked in 2015 and 5 days before it was hacked somebody saw you know an open debug interface for their console and blah blah blah and all of that. Now they ask us to login into into this IP to this IP. So now we are in. We can click on complete. In this case we are in and then they ask us to log to the console of it.

So I will go to the console. This is what they ask us to do. So now we are in the console right? Um they asked us to run a command and print. So this is like a Python code command.

It's saying that if you print ls/l. So ls/l is just displaying the files that you have in whatever directory you're in. Remember we used it before where I use lx to display the document that we have in the root. So is the same. It's just written in python in this case.

So I would copy and paste and run it. And here we have all the files. And everything here means something really. So normally we have a honer, we have users, we have group and all of these RWR, you know, they mean something. They mean read, they mean rise, they mean execute.

So but I would be going into this I think when I'm explaining some of the directory in Linux and and the rest. So now as you can see that we have uh this one also means different thing user group user group dates created. W I think this is like the file um you know uh like the MB of the file and then the names of the file. Now they're asking us a question. What is the database file in the directory?

As we know that database ends with DB. So it's very simple to see to do DB. That's the answer for this one. It's very simple. DB.

So this is security misconfiguration. We shouldn't be able to have access to the files through the console, right? We shouldn't be able to see all of this and we are able to see them because it was not configured properly. Now uh as we see this app py it's a python file and they ask us we the python file that contains the source code right and we shouldn't be able to see where the you know the python file having the source code now they said what is the secret flag in the source code it means that we have to actually read this file and like I said cat is a very important command um it's powerful I was recently asked about it H for some very weird reason I forgot and I kept telling the person nano because person was like if you want to display something Linux h what will you use and because I I have built a culture of laziness of using nano to even if I don't want to edit that file I just use nano see what is inside then you know you control x okay and then control ho I think something like that x means save then okay to retain the name of the file and Ctrl X to exit the file because of I have built a culture of laziness of doing that I'll ask and then cat never came into my mind I do use cats but so cat is a very important command and we are going to use it here again they ask us that we should modify the code to read the content of this so they asking us to modify this code to read the content of app. py py so we can you know which contains the application source code so we can see the secret flag inside it's very simple we just go back to the code we built before and like it's a python so because it's a python code we don't even need to mess with every other thing like open read print and thereabouts we just need to cut that particular file they ask us to to display you know py if you cut it just display everything in that file.

And voila, you have it. And so we have the source code. So we can go through it to see where the secret flag is. And I think I saw it somewhere. Yes, the secret flag.

As you can see, it's here. So the secret flag is TH triacme. Just a tiny misisconfiguration. So copy and I will paste it here and submit. And so we have it and that is the end of our tax 5.

I'll try my best to go through few other task and then just summarize the rest and wrap up this um session on OAB's top 10. So see you next time. [Music]

---

## More in OWASP Top 10

- Previous: [🔐 OWASP Top 10 2021: Broken Access Control & Cryptographic Failures Explained! 🔐](2025-07-19-owasp-top-10-2021-broken-access-control-cryptographic-failur.md)
- Next: [🔐 OWASP Top 10: Vulnerable and Outdated Components \| Identification and Authentication Failures](2025-08-02-owasp-top-10-vulnerable-and-outdated-components-identificati.md)
