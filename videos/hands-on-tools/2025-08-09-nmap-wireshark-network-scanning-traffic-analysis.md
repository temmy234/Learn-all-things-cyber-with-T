---
title: "Nmap & Wireshark | Network Scanning & Traffic Analysis"
date: 2025-08-09
video_id: ICNMRP0GyYo
url: https://www.youtube.com/watch?v=ICNMRP0GyYo
series: "Hands-on Tools"
tags: []
---

[Home](../../) | [All Hands-on Tools videos](./)

# Nmap & Wireshark | Network Scanning & Traffic Analysis

**Series:** Hands-on Tools &nbsp; **Published:** 2025-08-09

[![Video thumbnail](https://img.youtube.com/vi/ICNMRP0GyYo/hqdefault.jpg)](https://www.youtube.com/watch?v=ICNMRP0GyYo)

[Watch on YouTube](https://www.youtube.com/watch?v=ICNMRP0GyYo)

## Description

In this practical session, we explore two essential tools for network security — Nmap for active scanning and Wireshark for deep packet analysis. Whether you're preparing for cybersecurity certifications, learning ethical hacking, or building your network troubleshooting skills, this hands-on walkthrough will guide you step-by-step.  
  
✅ What You’ll Learn:  
  
How to use Nmap for host discovery, port scanning, and service detection  
Interpreting scan results and identifying potential security weaknesses  
Capturing network traffic with Wireshark  
Analyzing packets to detect suspicious activity and troubleshoot issues  
Real-world use cases for both tools in penetration testing and network defense  
  
💻 Perfect for beginners and intermediate security enthusiasts looking to gain confidence in essential network analysis skills.  
  
🔔 Subscribe for more hands-on cybersecurity tutorials and tool demonstrations!  
  
#Nmap #Wireshark #EthicalHacking #CyberSecurity #NetworkAnalysis #PenetrationTesting #NetworkSecurity #TryHackMe #PacketAnalysis #NetworkScanning

## Transcript

Hi everyone, welcome to today's episode on Len Cyber. Today I will just be taking the introductory part. I won't be teaching today. Someone else will be teaching. So after the introduction part, you'll be hearing the person's voice and the person will be taking Anson lab on end map.

You know what end map is. So I'll look away from the camera and just give you a little bit of you know introduction into the topic just before the person jumps into the topic. [Music] So I have decided to look for the most basic you know explanation that I can get online about what end map is. What can you use MAP for just before the specialist you know does answer regarding this topic so that we can all you know since you understand that the channel is for an absolute beginner so we also don't want to bombard you with something that would not make sense to you. So you will be seeing my my screen from here.

You can all see my screen. So what is end map? It's just a short form for network mapper. It is a very powerful tool. It's used for network discovery.

It's used for security auditing. It allow you know devices on a network to be identified. you it also helps you to see the ports that are open to discover open ports and also to see the services that are running on those ports. So it's usually used by people in network cyber security professionals like oursel and so what are the key features you know it helps to discover the host that's the device on the network it helps to scan the port to see which ports are open on devices it helps to see the services that are running on the open port and what their versions are. It depends on the command that you're using the end map with.

It can also be used to for OS detection and and so on and so forth. And some of the basic command of end map we have is just you know using ordinary end map the target like the IP where you're targeting. You can use it to do basic scan. You can ping scan which identify which hosts are online using um - SM and so on. As you can see from the screen, um basically these are like the basic things and these are the things also that this um specialist coming after me will be explaining using you know um end map command with Anton and all the rest.

So you would hear his voice immediately after mine. So stay tuned [Music] &gt;&gt; and today we'll be looking at MAP using web application and please this video is actually for educational purposes only. Scanning an unauthorized network or a web application without the permission of the individual or organization right is actually illegal. So we'll be using a vulnerable website to actually carry out this procedure and and in the process of this video I'll show you how to connect using tnet and I'll also show you various things you can do using um wireshark for um normal packet analysis. Then as we dive on you'll see various things I'll be explaining and what each um command in end map does as we scan our target.

Right. So first of all we open um wire shark so that it's turned on and we can we can actually carry out those scans right and get better explanation. So we do sudo wire shack right sudo wire shack uh and we impute our password. So opening wireshark is to actually get the network um packet that is being transmitted at the moment from this particular network. So join me as we scan test php.v.

So we turn on wireshark so that it can capture um packets right and then first of all we want to know whether our host is up. So we will run an MAP scan right mnp web.com. So by scanning we actually know that okay it says our host is up. So another um scan we can actually run is the sin scan, right? So um we can that's kind of stealthy.

It's a stealthy kind of scan. So you run m map dash s c testphon web.com Amen. So while it's actually scanning, right, MAP is an active reconnaissance tool, right? Which means what does an active reconnaissance tool do? An active reconnaissance um tool is a tool that sends target probe to or probes to that um targeted network or system right.

So as he scans the system is sending probes right traffic and if there is a security implementation of um if there's a security implementation like IDS IPS and all other um security measures put in place yes it obviously block firewall now so in order to check for web application firewall within a particular system You can use wolf right wa then w w w w w w w w w w w w w w w w w w w w w w w w A W O F but it is in zero right so 00F that's w so you use it to scan for web application firewall and know what particular firewall that particular application or service is using at the moment it could be flat um cloudfare it could be safety net firewall or or any other firewall that is actually put in place. So this is it and as you can see we have um one open service which is HTTP and you can see it. So now another thing we can actually do while testing um or scanning a network is to know what um particular server version that particular network or system or web application is running on. And to do that we have you run n map um sv then test php.von von web.com right so this will actually show the kind of version or whatever version that particular application is using at the moment right and as you can see is actually capturing a lot of TCP packets um of synchronity right which means that we actually sending probes to the network right but if you notice is there are not really any much acknowledgement here but I before the end of this video I'll explain as we dive on. So um let's dive into the last scan we made and okay it's still in process.

So um we'll wait for a particular time and a while for it to actually scan the network thoroughly and know what is in that particular network. So let's dive in. Um um while this scan is processing, we can actually run further scans, right? So another scan we can actually run is um the MAP aggressive scan. This is a scan that actually detects the version.

It actually detects the OS version, the server version or whatever um software version they using. It performs a lot of tasks, right? And yes, it's an amazing scan. That's why it's called the aggressive scan. Okay, we have actually finished scanning and we can see we only have one port open and is uh in GX, right?

and the software version or service version is 1.19. Right? So let's run um the next scan which is the aggressive scan. Right? So you use m map dot uh s a capital letter a test php.von von web.com.

So we run this scan. This scan is going to take a lot of time. There is a reason why it's actually called the aggressive scan because it is very very aggressive, right? So it's going to detect the OS is going to detect a lot of lots of scan, right? Is going to detect a lot of things.

That's why it's called the aggressive scan. So let me create another terminal while we run other scans and I explain to you what and what each of the scan does. Right? So we have the um we have the end map scan that is this right. This is to actually enumerate um enumerate vulnerabilities within MAP system.

And this scan here is to brute force um what subdomain it's actually using at the moment. Then for this um is actually to um check for hidden directories within um that particular web application. So um let's start with the um script right let's see what vulnerability we can actually find in end map. So uh 78 in test PHP. So I run this and as MAP is running it, we can actually go check for the other one we run and okay as you can see right that we have the service version um we have the um um trace route right as part okay it actually use an AWS cloud service um also So you can see that the OS is actually Microsoft Windows XP 2012 and Linux 2.4.

And this you can see the um OS guesses is actually guess. So you can see no exact OS masses for the host test condition um non ideal. Then network distance two hops right as you can see OS um OS and service detection performed. Um if any incorrect result you can result to mm map.org. So let's go back to our scan and see what our scan definitely has.

Right. So another scan we can actually perform is um is the directory brute force right uh let's perform that so I go to my history so um one way to actually perform this directory buffers is by running this command right so um and it runs a directory brute force right a a brute force to see whether there are any subdomain right within end map um or within that application that we are trying to actually test right so okay it said it has run um the brute force and there is no um subdomain or any domain that um accompanies this test PHP. To confirm that you can use asset finder um test php.von von web.com to check for available assets right or subdomain within that application right okay you can see it from here that there are no other subdomain right there's only test phpv right so now another scan we can actually carry out is is the um directory brute force, right? The directory to know what particular directory that um a web application is actually running at the moment. Right?

So to know what what directory a web application is running at the moment, we use um this command. Okay. 69. I will use this command to know the um directory of the web application whether it has an admin directory login directory. Okay, that's not it.

Oh, I think that's the other scan that we actually carried out. Okay, this is the scan to actually know the directory. Then this scan we actually carried out is to know for um check for HTTP vulnerabilities within web application. Right? So this scan is not yet complete.

So like I said again this scan is used to check for vulnerability within web application. Right? And this one is used to check for um directories right like admin um other directories within that particular web application. Another tool that we can use to check for directories for it's a fuzzer. It's used to actually check for web application directory.

And if you um if you go to this place let's go here. You can see it usually come um pre-installed or you can install it right. Oh sorry is f off right f off that's force faster yu you can use it to force web application you can use it to force directory within a web application but we won't be we won't be diving into that today right u we are going to be doing other things relating to m map today and not um any other thing so Now, okay, you can see that it has enumerated the directories. We have the login, we have the custom XML. And another thing I told you that I will be teaching you today is actually how to connect to open services.

So, we discovered that some services were open, right? And let's see whether we can connect to those services. s php.von von web com right so we discovered while we were actually scanning that some particular um services were open right and some were filtered as we can see here host is up um port 53 is filtered Now when it comes to filtered um filtered um packets or filtered um ports right these are ports that are currently being blocked by network interference um firewall IDs IPS. So these are the factors that can lead to a service being filtered at the particular moment. It can be environment also maybe instability of your particular network could cause um the port to be filtered.

So let's dive ahead and connect to telnet. Okay, it's trying to connect and in the process of connection right we will see um services that are running on pelnet and what pelnet is all about. So tnet is a connecting to right is the unsecured version of the secure shell right SSH SSH actually when being connected to you can transmit data in um secured or encrypted format right but while using tnet data that is being sent through tnet is not encrypted at all right it is not encrypted at all it is transmitted in plain text just like the HTTP right so that's the difference between tnet and SSH ssh um provides encryption then tnet provides um plain text it's just like http and httpx right so that's one way to connect into tnet when it um connect to open port when a service is actually up and open after um any type of scan you've actually run on that particular service. Right? So for this scan we were trying to enumerate vulnerabilities um HTTP known vulnerabilities but we were w able to get it.

There might be some misconfiguration right there might be some misconfiguration right that has led to that right. So um yes like I said we will be diving over to wireshark to see um whatever stuff we have captured so far. So I'll be stopping this and let's see whatever packets we have captured so far. So um you can see uh DNS DNS test von web um ar you can see there are some back pockets here right maybe it was experiencing some network lag in the process of connection right uh you can see um it has been sending um Okay, you can see this for northbound. You can decide to follow TCP, right?

Um and see what is in this HTML um text, right? Let's follow TCP. Okay. HTTP. Okay.

Okay. Mode of call list name. Okay. These are various scans we carried out right on our particular target right okay vulnerability scanner okay book this is just um test PHP interface right it is their interface that's the HTML dot um HTML text right that we saw over here then Yes. So these were packets captured while we were carrying out the scan.

And you can see that once it sends an acknowledgement, it sends a fak sync and um sin um fak which means that it fak is like you didn't get like I told you fak is like it didn't get the packet or get anything right because it is actually filtered right CCP normally has um a particular handshake right it's called the three-way handshake It starts with a scene then it goes to a sin um act then before the um acknowledgement. So um we come to the end of this video. See you on the next one. [Music]

---

## More in Hands-on Tools

- Previous: [🔍 How to Install Kali Linux & Use Sherlock for CTF Challenges \| Step-by-Step Guide 💻](2025-07-12-how-to-install-kali-linux-use-sherlock-for-ctf-challenges-st.md)
- Next: [🔐 Metasploit Hands-On Tutorial \| Practical Exploits](2025-08-16-metasploit-hands-on-tutorial-practical-exploits.md)
