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

Hi, everyone. Welcome to today's episode on LenoT Cybersecurity. Today, I will just be taking the introductory part I won't be teaching today. Someone else will be teaching. So after the introduction part, you'll be hearing the person's voice and the person will be taking Anson Lab on Nmap, you know, what Nmap is. So I'll look away from the camera and just give you a little bit of, you know, introduction into the topic just before the person jumps into the topic.

So I have decided to look for the most basic, you know, explanation that I can get online about what Nmap is, what can you use Nmap for just before the specialist, you know, does Anson regarding this topic so that we can all, you know, since you understand that the channel is for an absolute beginner. So we also don't want to bombard you with something that would not make sense to you. So you will be seeing my screen from here. You can all see my screen. So what is Nmap? It's just a short form for network mapper. It is a very powerful tool. It's used for network discovery. It's used for security auditing. It allows, you know, devices on a network to be identified. It also helps you to see the ports that are open to discover open ports and also to see the services that are running on those ports. So it's usually used by people in networks, service security professionals, like ourselves. And so what are the key features? You know, it helps to discover the hosts as the device on the network. It helps to scan the ports to see which ports are open on devices.

It helps to see the services that are running on the open ports and what the versions are. It depends on the command that you're using the Nmap with. It can also be used for OS detection and so on and so forth. And some of the basic command of Nmap we have is just, you know, using ordinary Nmap, the target, like the IP where you're targeting. You can use it to do basic scan. You can ping scan which identify which hosts are online using dash SM and so on as you can see from the screen.

Basically, these are like the basic things and these are the things also that these specialists coming after me will be explaining using, you know, Nmap command with Anson and all the rest. So you would hear his voice immediately after mine. So stay tuned. And today we'll be looking at Nmap using web application. And please, this video is actually for educational purposes only. Scanning an unauthorized network or a web application without the permission of the individual or organization, right, is actually illegal. So we'll be using a vulnerable website to actually carry out this procedure. And in the process of this video, I'll show you how to connect using Telnet. And I'll also show you various things you can do using wire shack for normal packet analysis. Then as we dive on, you'll see various things I'll be explaining and what each command in Nmap does as we scan our packet. Right. So first of all, we open wire shack so that it's done done and we can

we can actually carry out those scans, right, and get better explanation. So we do sudo wire shack, right? sudo wire shack. And we impute our password. So opening wire shack is to actually get the network packet that is being transmitted at the moment from this particular network. So join me as we scan sphp.von.web. So we turn on wire shack so that it can capture packet, right? And then first of all, we want to know whether our host is up. So we'll run an mmap scan, right? mmap-sn sphp.von.web.com. So by scanning, we actually know that, okay, it says our host is up. So another scan we can actually run is the same scan, right? So we can that's kind of stealthy. It's a stealthy scan of scan. So you run mmap

mmap-sc sphp.von.web.com. So while it's actually scanning, right, mmap is an active reconnaissance tool, right? Which means what does an active reconnaissance tool do? An active reconnaissance tool is a tool that sends target probe to or probes to that targeted network or system, right? So as it scans, the system is sending probes, right, traffic. And if there is a security implementation of, if there is a security implementation like IDS, IPS, and all of that security measures put in place, yes, it's obviously blocking like firewall now. So in order to check for web application firewall within a particular system, you can use WAWOLF, right? WAWOLF, WAF, but it's in zero, right? So 00F, that's WAWOLF. So you use it to scan for web application firewall and know what particular firewall that particular application or service is using at the moment.

It could be cloud, it could be safety net firewall or any other firewall that is actually put in place. So this is it. And as we can see, we have one open service which is HTTP and you can see it. So now another thing we can actually do while testing or scanning a network is to know what particular server version, that particular network or system or web application is running on. And to do that, you run Nmap SV, then test PHP.oneweb.com,

right? So this will actually show the kind of passion or whatever passion that particular application is using at the moment, right? And as you can see, it's actually capturing a lot of TCP packets of synchrony, right? Which means that we're actually sending probes to the network, right? Well, if you notice, there are not really any much acknowledgement here. Well, before the end of this video, I will explain as we dive on. So let's dive into the last scan we made and, okay, steering process. So we'll wait for a particular time and a while for it to actually scan the network thoroughly and know what is in that particular network.

So let's dive in. While the scan is processing, we can actually run for the scans, right? So another scan we can actually run is the Nmap Aggressive Scan. This is a scan that actually detects the version, it actually detects the OS version, the server version, or whatever software version they are using. It performs a lot of tasks, right? And yes, it's an amazing scan. That's why it's called the Aggressive Scan. Okay, we have actually finished scanning, and we can see we only have one port open and it's in Gnex, right? And the software version or service version is 1.19, right? So let's run the next scan, which is the Aggressive Scan, right? So you use mmap.s.a, capital letter A, test, keyhp.voneweb.com.

So we run this scan. This scan is going to take a lot of time. There's a reason why it's actually called the Aggressive Scan because it is very, very aggressive, right? So it's going to detect the OS, it's going to detect a lot of, lots of scan, right? It is going to detect a lot of things. That's why it's called the Aggressive Scan. So let me trade another terminal while we run other scans and I explain to you what and what each of the scans does, right?

So we have the nmap scan that is this, right? This is to actually enumerate vulnerabilities within mmap system. And this scan here is to brute force what subdomain it's actually using at the moment. Then for this is actually to check for hidden directories within that particular web application. So let's start with the script, right? Let's see what vulnerability we can actually find in nmap.

78 in test PHP. So I run this and as mmap is running it, we can actually go check for the other one we run. And okay, as you can see, right? That we have the service version. We have the trace route, right? As for TCP. Okay, it actually uses AWS cloud service.

Also, you can see that the OS is actually Microsoft Windows XP 2012 and Linux 2.4. And this you can see the OS guesses, is actually guess. So you can see no exact OS masses for the host. Test condition, non-ideal, the network distance, two hops, right? As you can see OS and service detection performed. Even in correct result, you can result mmap.org. So let's go back to our scan and see what our scan definitely has, right? So another scan we can actually perform is

the directory brute force, right? Let's perform that. So I go to my history. So one way to actually perform this directory brute force is by running this command, right? So 66. And it runs a directory brute force, right? A brute force to see whether there are any subdomain, right? Within nmap or within that application that we are trying to actually test, right? So, okay, it said it has run the brute force and there is no subdomain or any domain that accompanies this test PHP. To confirm that, you can use asset finder sphp.vonweb.com to check for available assets, right? Or subdomain within that application. Right? Okay, you can see it from here that there are no other subdomain, right? There's only sphp.vonweb, right? So now another scan we can actually carry out is the directory brute force, right? The directory to know what particular directory that a web application is actually running at the moment, right? So to know what directory a web application is running at the moment, we use this command, okay? 69. I will use this command to know the directory of the web application, whether it has an admin directory, login directory. Okay, that's not it. Oh, I think that's the other scan that we actually carried out. Okay, this is the scan to actually know the directory, then this scan we actually carried out is to know for check for HTTP vulnerabilities within web application, right? So this scan is not yet complete. So like I said, again, this scan is used to check for vulnerability within web application, right? And this one is used to check for directories, right? Like admin, other directories within that particular web application.

Another tool that we can use to check for directories, it's a fuzzer. It's used to actually check for web application directory. And if you go to this place, let's go here, you can see it's usually come pre-installed or you can install it, right? Oh, sorry, it's fuf, right? fuf, that's first, faster, useful. You can use it to fuz web application. You can use it to fuz directory within a web application, but we wouldn't be diving into that today, right? We are going to be doing other things relating to Emma today and not

any other thing. So now, okay, you can see that it's as enumerated with directories. We have the login, we have the first domain XML. And another thing I told you that I will be teaching you today is actually how to connect to open services. So we discovered that some services were open, right? And let's see whether we can connect to those services. So we discovered why we were actually scanning that some particular services were open, right? And some were filtered, as we can see here, host is open, port 53 is filtered.

Now, when it comes to filtered packets or filtered ports, right? These are ports that currently being blocked by network interference, firewall, IPS, IPS. So these are the factors that can lead to a service being filtered at a particular moment. It can be environment also, maybe instability of your particular network could cause the port to be filtered. So let's dive ahead and connect to Telnet. Okay, it's trying to connect. And in the process of connection, right, we'll see services that are running on Telnet and what Telnet is all about.

So Telnet is connecting to, right, is the unsecured version of the secure shell, right? SSH. SSH, actually when being connected to, you can transmit data in secured or encrypted format right? But why using Telnet data that is being sent through Telnet is not encrypted at all, right? It is not encrypted at all. It is transmitted in plain text, just like the HTTP, right? So that's the difference between Telnet and SSH. SSH provides encryption, then Telnet provides plain text. It's just like HTTP and HTTPX, right? So that's one way to connect into Telnet.

When you connect to open port, when a service is actually open, after any type of scan, you've actually run on that particular service, right? So for this scan, we're trying to inherit the vulnerabilities, HTTP known vulnerabilities, but we weren't able to get it. There might be some misconfiguration, right? There might be some misconfiguration, right, that has led to that, right? So yes, like I said, they will be diving over to Wireshark to see whatever stuff we have captured so far. So I'll be stopping this and let's see whatever packets we have captured so far. So you can see DNS, DNS S1 web, ARP, you can see there are some backpacks here, right? Maybe it was experiencing some network lag in the process of connection, right? You can see it has been sending, okay, you can see this off or not found. You can decide to follow TCP, right, and see what is in this HTML text, right? Let's follow TCP, okay, HTTP,

okay, mode of call, this name, okay, these are various kinds we carried out, right, on our particular target, right, okay, vulnerability scanner, okay, girls book, this is just this PHP interface, right, it is their interface. That's the HTML dot,

HTML dot text, right, that we saw over here. Then yes, so these were packets captured while we were scaring out the scan. And you can see that once it sends an acknowledgement, it sends a FinAC sync and sync FinAC, which means that FinAC is like, it didn't get like, I told you FinAC is like, it didn't get the packet or get anything, right, because it is actually filtered, right. TCP normally has a particular handshake, right, it's called the three-way handshake. It starts with a sync, then it goes to a sync, then before the acknowledgement.

So we come to the end of this video. See you on the next one.

---

## More in Hands-on Tools

- Previous: [🔍 How to Install Kali Linux & Use Sherlock for CTF Challenges \| Step-by-Step Guide 💻](2025-07-12-how-to-install-kali-linux-use-sherlock-for-ctf-challenges-st.md)
- Next: [🔐 Metasploit Hands-On Tutorial \| Practical Exploits](2025-08-16-metasploit-hands-on-tutorial-practical-exploits.md)
