---
title: "🔐Video Recap: OWASP Top 10, Nmap & Metasploit 🚀"
date: 2025-08-24
video_id: TrZeT4Tr8qw
url: https://www.youtube.com/watch?v=TrZeT4Tr8qw
series: "OWASP Top 10"
tags: []
---

[Home](../../) | [All OWASP Top 10 videos](./)

# 🔐Video Recap: OWASP Top 10, Nmap & Metasploit 🚀

**Series:** OWASP Top 10 &nbsp; **Published:** 2025-08-24

[![Video thumbnail](https://img.youtube.com/vi/TrZeT4Tr8qw/hqdefault.jpg)](https://www.youtube.com/watch?v=TrZeT4Tr8qw)

[Watch on YouTube](https://www.youtube.com/watch?v=TrZeT4Tr8qw)

## Description

In this video, we break down three essential pillars of cybersecurity:  
✅ OWASP Top 10 – the most critical web application security risks every developer and security professional should know.  
✅ Nmap – the powerful network scanning tool used for discovering hosts, services, and potential vulnerabilities.  
✅ Metasploit – the go-to penetration testing framework for exploiting, testing, and validating security defenses.  
  
Whether you’re preparing for certifications, sharpening your ethical hacking skills, or just staying up to date with security best practices, this recap will give you the insights you need to understand how these tools and frameworks work together to protect (or test) systems.  
  
👨‍💻 Perfect for:  
Security enthusiasts  
Developers & IT professionals  
Students preparing for cybersecurity interviews & exams  
  
📌 Don’t forget to like, share, and subscribe for more cybersecurity deep-dives and practical tutorials!  
  
#CyberSecurity #OWASP #Nmap #Metasploit #EthicalHacking #InfoSec

## Transcript

[Music] I will be sharing my screen. So I'm sharing my screen from here. As you can see, we have gone through uh the labs for you know um broken access control, cryptographic failure, injection, insecure design and security miscon. Now we would go into the lab of variable and outdated components. If you have been following my channel, you'd understand what vulnerable and outdated components really means.

So it means that you maybe on your application you have a part of it or all of it that have been outdated that you have an update version but you have not really updated you know the application or you know whatever it is and it's now vulnerable. So uh for example you know a company did not update their WordPress for a few years and when you look at uh you know using a tool like WordPress scan you will see that their version is 4.6 and it reveals and you know quick research would reveal that 4.6 is vulnerable to unauthenticated rce remote code execution exploits. So there is a database that you can use to check this um you know um exploit. I I'll be showing that database when we get into the lab. But this is just an example to show you that maybe a company is using a particular application that they've not updated for a long period of time and then this application is now vulnerable which would make it prone to attack you know from attackers.

Um so we have read this part. Now let's go into the what the exploit looks like. As you can see from the screen that you know um we're trying to find an exploit. This is the name of the application. This is the version.

This is software. This is the version. And so we're trying to look for whether this is vulnerable. So the first thing we want to do is to access to start our machine. Now once we start our machine, I'll be able to start the attack box and then I'll quickly go back to the exploit.

So now we know, you know, we know what we're looking for. H in some cases we'll just be provided with the software and the version um or we run some command to see the version. As you can see in um in the previous labs we did look for a version somewhere using uh cat/etc/os-re to see the version. Um so in this case we already have the software we already have the version. So we'll be checking this exploit database to see if there's something on it.

So and remember that we are in this lesson and in this exploit we are more focused on you know on authenticated remote code execution and something around remote code execution. So in this case also we are looking for remote code code execution like you can see in the image. I'd like to show this exploit first before we then go into the lab that we are supposed to solve. So I'll be showing you how this exploit look like. I'm just waiting for this machine to to be up.

And so um from this um exploit on this database, we can already download the Python document that contains the exploit would have it in. Once we have it in and we correct some errors on it, we'll just run this command. And once we run the command, we'll be able to see that now you know we can the exploit is visible. All right. And then we will use this same um way to actually open up the exploit for our own lab also.

But you know enough of talking and let's go to exploit database. So I'm just copying the link and then I'm using Firefox rather paste the link in see how it looks like. So this is how the database looks like. Um then we can use the name of the software to search. So sometimes when you are doing research about to see whether an application is vulnerable you could also check something like this for educational purpose only.

You could also check something like this just to see if there's something on exploit database. So because this is the one we interested in and this is the exploit itself, we can download it from here. So let's say we download the exploit. We see it downloaded. Now it's downloaded is a Python file.

And we can now go into the uh into the terminal to run that command. So because it's a Python file, we can use Python you know to run the command on that file. Can see the name of the name of the file is 47 py. So if we run it, it will come back with an error. An error that something is wrong that we need to you know comment out like you can see something is not defined.

So we need to comment it out from the explanation here. Um you see this line needs to be commented. So because the line needs to be commented, we can just nano and go to the file. Again like I mentioned that you can use nano as an editor in previous lesson. So you can nano and go into the file.

As you can see this is what they are referring to the CV 2019. So you just need to scroll there and comment it out. And what does it mean to comment it out? Just had an ash and you've commented it out. Now you need to save it.

So control O okay and control exit. Then you're back. So it's saved correctly now. And if you run it as Python, you know, and then add your host. As you can see from the screen, your local host is what you need to add in this case.

Sorry, I mean I did it even without adding the locals to be honest. So, and here we go. So, we have the result. Um, yeah, we have the result. And so because we have been able to achieve it with this example, we then you know click complete because we don't need anything.

Now we go into our lab. So in the lab they ask us to navigate to this page and I will open the now it's very simple this way I'm explaining it but is normally other than this when you don't know what you're looking for here we have an idea we know that this application is vulnerable we already know that it's a vulnerable application normally you should be testing to see if it's vulnerable. But in this case, you already have an idea that it's vulnerable. Now, we need to check this on exploit database in relation to anything that has remote code execution. Remember this is our focus mainly.

This is our focus. So, I would be using different keyword. You can use something like online bookstore. And I think when I decide to use online bookstore, I didn't see anything related. So I decided to space out you know bookstore and then checking through to see if I can see anything related to remote code execution.

This is where it is from this point. This um tick actually show that they verify this exploit. This um you know times shows that is yet to be verified. So we are good with this one because it's also verified. Even if it's not verified I think you know a lot of people are working on the database.

So we download this also as a file. Now again like we did initially we go to our terminal you already know the name of the file. So we go to our terminal and we we impute the name of the file. In case you don't know the name of the file that's fine. You can always ls and try to see the name of the file.

I showed you what ls means. So as you can see we have two files. The first one was the one we initially used for the exploit. Now the second one is the one we just downloaded. So if you use the same command let's see what this has to be.

Okay. So we need to put the URL of the website. Remember I was trying to add the host at some point but you know we didn't need it. Now we need to actually put this URL. I'll copy it.

we need to actually add it to be able to access that exploit. So now we have it and it's asking whether we want to launch the shell, we say yes. Now we have an error and because this um this room is actually not a very recent room. So you know I was having this error and trying to see you know how to get by. But then I discovered that we don't actually have to use um just Python.

Python 3 would work better actually. So I added three to this. And then it's asking for yes or no. Of course is yes. And then the shell is launched.

So with this remote code execution means that you can just impute code that would remotely execute itself. So in this case they said we should look for the content of this file. This is a file that we can access through this shell. So they said we should look for the content. Remember I told you what cat can do.

Cats can display things. Remember that I mentioned that cats can display things. Nano can edit things. So with cats I can easily just go into that directory and see what is inside. And as you can see I already have my flag.

Is that simple? If it's a whole bunch of lot of things and maybe you can also search through to see where your flag is and as simple as that you already have our flag. So what is end map? It's just a short form for network mapper. It is a very powerful tool.

It's used for network discovery. It's used for security auditing. It allow you know devices on a network to be identified. you it also helps you to see the ports that are open to discover open ports and also to see the services that are running on those ports. So it's usually used by people in network cyber security professionals like oursel and so what are the key features you know it helps to discover the host that's the device on the network it helps to scan the port to see which ports are open on devices it helps to see the services that are running on the open port and what their versions are.

It depends on the command that you're using the end map with. It can also be used to for OS detection and and so on and so forth. And some of the basic command of end map we have is just you know using ordinary end map the target like the IP where you're targeting. You can use it to do basic scan. You can ping scan which identify which hosts are online using um - SM and so on.

As you can see from the screen, um basically these are like the basic things and these are the things also that this um specialist coming after me will be explaining using you know um end map command with Antonson and all the rest. So you would hear his voice immediately after mine. So stay tuned [Music] &gt;&gt; and today we'll be looking at MAP using web application and please this video is actually for educational purposes only. Scanning an unauthorized network or a web application without the permission of the individual or organization right is actually illegal. So we'll be using a vulnerable website to actually carry out this procedure and and in the process of this video I'll show you how to connect using telnet and I'll also show you various things you can do using um wireshark for um normal packet analysis.

Then as we dive on you will see various things I'll be explaining and what each um command in end map does as we scan our target. Right. So first of all we open um wire shark so that it's turned on and we can we can actually carry out those scans right and get better explanation. So we do sudo wire shack right sudo wire shack uh and we impute our password. So opening wireshark is to actually get the network um packet that is being transmitted at the moment from this particular network.

So join me as we scan test php.v. So we turn on wireshark so that it can capture um packets right and then first of all we want to know whether our host is up. So we will run an MAP scan right mnp web.com. So by scanning we actually know that okay it says our host is up. So another um scan we can actually run is the sin scan, right?

So um we can that's kind of stealthy. It's a stealthy kind of scan. So you run m map dash s c testphon web.com Amen. So while it's actually scanning, right, MAP is an active reconnaissance tool, right? Which means what does an active reconnaissance tool do?

An active reconnaissance um tool is a tool that sends target probe to or probes to that um targeted network or system right. So as he scans the system is sending probes right traffic and if there is a security implementation of um if there's a security implementation like IDS IPS and all other um security measures put in place yes it obviously block a firewall now so in order to check for web application firewall within a particular system You can use wolf right w a then w w w w w w w w w w w w w w w w w w w w w A f W O F but it is in zero right so 00F that's w so you use it to scan for web application firewall and know what particular firewall that particular application or service is using at the moment it could be flat um cloudfare it could be safety net firewall or or any other firewall that is actually put in place. So this is it and as you can see we have um one open service which is HTTP and you can see it. So now another thing we can actually do while testing um or scanning a network is to know what um particular server version that particular network or system or web application is running on. And to do that we have you run nm map um sv then test php.von von web.com right so this will actually show the kind of version or whatever version that particular application is using at the moment right and as you can see is actually capturing a lot of TCP packets um of synchronity right which means that we actually sending probes to the network right but if you notice is there are not really any much acknowledgement here but I before the end of this video I'll explain as we dive on.

So um let's dive into the last scan we made and okay it's still in process. So um we'll wait for a particular time and a while for it to actually scan the network thoroughly and know what is in that particular network. Metas loit is an open source penetration testing framework. It is developed to help security professionals to identify to exploit and validate vulnerability in system and network. Um you can use it on different platform windows, Linux and um Mac OS.

You can use it on your on your Kali too because of course it's Linux. So um what are the features that makes you know metasloit very very important? It helps to exploit database. It has like over 100k real time exploit. Um it's customized payload which is very important and the session that I'll be taking this part would show you how to create a payload.

Um it works on different platform. I'd mentioned that before. It can also integrate with other tools like end mapap the one we did last week and the rest. And it can also provide you with workspace. So you can do various projects simultaneously.

So this is one of the you know very key feature of metasloit. &gt;&gt; In today's video I'll be teaching you how to gain access to um your victim's machine using metasloit. Um first of all we are going to use um MS Venom to actually create the payload in which we are going to use to gain access into our victim's machine. Right. So um you can see in this command that we have a space left for our Kali IP and to get the Kali IP you need um to use if config to generate the particular IP that we need for the attacker's machine.

So you fill in the blank space which is if config put um the IP address from our attacker's machine right. So and then after putting that we run the command. So wait for some while the MS venom MS Venom is actually loading and creating our payload at the moment. So after that the payload has loaded we move to the next step which is actually um running MF console right that's MFFF console that's the metasloit framework right and we load for it to we'll wait for it to actually boot up right so after it's done booting then we move to the next step. So after this um we actually run use exploit multi/handler right as our next command in this video.

So we'll use this command to actually um state our exploit procedures. So after you put this command in MF console, you actually use your enter button. So the next step we are going to take is that we are going to set our exploit to Windows right and then we click enter. So when we do that we're actually setting the exploit in which metasloit would actually um use to actually carry out the reverse connection in the system. So another step we are going to actually do is to list all options right to know whether um all settings and configuration are actually in place right so if there's um if we don't have our local host IP address in place then we actually include that um yes we actually include that in this so that we can actually get um a very um you can actually listen to our our target system on our Kali machine.

So you use um next step to use is that you use set local host to the attacker's IP address that is the Kali IP address like I said from the beginning. So you use this set l host to this particular IP address then list all options right. So if you list all options you'll see that this particular um IP address has been included in our command right it has been included in our configuration right so that's what it does when we set um LH host to the specific IP address. Yes. And you can see that the IP address has been included in our configurations and setting.

So the next step we are going to take is that we are going to enter exploit right and create a listener right so that we can get the communication between our windows machine and our Kali machine so the listening session has already started right so after this we'll actually um actually open our shell right and drag it or move it to our Windows system so that we can execute it from there. So, and I'll be taking you through the process of how to actually do this, right? So we'll carry the shell that was created by MFS console MS Venom right to move to our Windows machine so that we can actually carry out the exploit attack and gain um reverse connection to our um attackers machine which is our Cali at the moment. So we are actually going to drag the shell directly to our Windows machine. Right?

So drag the shell to our Windows machine and position it where we can see. So we open Kali and know cancel this. Then we are going to head back to our Windows machine to actually start um the process right. So once we click on um the shell right it's going to execute on our window on our attackers machine which is our Kali right and it will create a session a metapita session right so we wait for it to load So a metaptor session has been created in from our victim's machine to Kali, right? So I'm quite stuck here and I'll be using um dash help to get um commands that are in Windows, right?

um and run my process cuz I'm not really familiar with Windows that much. So we run shell and we've created a session right and if you run who who am I you will see that you're currently I'm currently in my system right which is Dell right so I'm currently in my system which is Dell and you can run several processes right like system info right you can run the system info to see what um system information is and you can also use um various command like ps to see um various processes that are running on the system. So, thank you for watching this video and we'll see you on the next

---

## More in OWASP Top 10

- Previous: [🔐 OWASP Top 10: Vulnerable and Outdated Components \| Identification and Authentication Failures](2025-08-02-owasp-top-10-vulnerable-and-outdated-components-identificati.md)
