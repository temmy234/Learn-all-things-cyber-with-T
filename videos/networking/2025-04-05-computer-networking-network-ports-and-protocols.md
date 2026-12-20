---
title: "Computer Networking - Network Ports and Protocols"
date: 2025-04-05
video_id: x94VucaMSo0
url: https://www.youtube.com/watch?v=x94VucaMSo0
series: "Networking"
tags: []
---

[Home](../../) | [All Networking videos](./)

# Computer Networking - Network Ports and Protocols

**Series:** Networking &nbsp; **Published:** 2025-04-05

[![Video thumbnail](https://img.youtube.com/vi/x94VucaMSo0/hqdefault.jpg)](https://www.youtube.com/watch?v=x94VucaMSo0)

[Watch on YouTube](https://www.youtube.com/watch?v=x94VucaMSo0)

## Description

In this video, we break down network ports and protocols, essential for understanding how devices communicate over the internet and local networks.  
  
✅ What Are Network Ports? – Learn about well-known ports (0-1023), registered ports (1024-49151), and dynamic ports (49152-65535).  
✅ Common Network Protocols – Explore TCP, UDP, HTTP, HTTPS, FTP, SSH, DNS, DHCP, SMTP, POP3, IMAP, and more!  
✅ How Ports & Protocols Work Together – See real-world examples of how different protocols use specific ports to transmit data.  
✅ TCP vs. UDP – Understand the key differences between connection-oriented and connectionless communication.  
  
💡 Perfect for beginners, IT professionals, and students preparing for certifications like CCNA, CompTIA Network+, or CEH!  
  
🎯 Like, Subscribe & Hit the Bell Icon to stay updated with the latest networking content!  
  
#Networking #NetworkPorts #TCP #UDP #CyberSecurity #CCNA #CompTIA #techexplained   
  
Follow us on X: https://x.com/latcwitht  
Follow us on Tiktok: https://www.tiktok.com/@latcwitht

## Transcript

[Music] Everyone, welcome to today's lesson on learn all things cyber with tea. Like you know my name is Dope and um initially last lesson I said we'll be discussing port and protocol this week and then IP addressing but looking at the fact that the video might be too long and then it's it's very um important that we dive really deep into IP addressing which is very important and then go into maybe subnetting. I'll be keeping today's video just on ports and protocol. So if you're new to Zarity, you might be wondering what is port then what is protocol. So so basically what and protocol I just um trying to break it down as simple as possible so that you can understand.

So what is port? Pot is like a numerical identifier for network services or application. So what equals numerical identifier? So they always come in numbers. So identify.

So what is protocol? Protocol. Protocol actually creates a kind of rule that govern data transmission and I'll explain this so that you understand it in simple terms. So say for example you have a building an apartment with a door. So usually the pot is like the door and this door could open to different rooms.

So think about pot as a door that could open to different rooms. It could open to a room with web browsing. It could open to a room with file sharing. It could open to a room with email. So port as the door.

Then protocol is like the rules that people have to follow in order to go through that door. So if I want to go into the door, what are the rules I have to follow? they have to move to the left slightly a little to the right. This is what you know protocol is about. So protocol is like a rule that you know data sharing data transmission must follow you know and then port itself is like the door the door entrance to different network services.

So usually the right definition for port is that port is a numerical identifier. It's just a number but that opens to different doors. So it differentiates you know different um network services from each other. you differentiate the one for web web browsing, the one for file sharing and I'll be going into details about all of these. So let's pick it one after the other.

Let's deal with ports first of all. So we have three categories of pots. We have the first one as the well-known ports. So number one we have well known ports and it ranges in number. It ranges from 0 to 1023.

These are the you know the numbers that the well-known ports could fall into. We have the second one. The second one is referred to as the registered port and it ranges from 1024 to 49151 is referred to as the dynamic or private port. So in case you're writing a security exam and they're asking you you know which number falls into what. So the dynamic or private port goes from 49152 to 535.

So these are the three categories of port and we'll be looking into the very popular ones that falls within this well-known port. Again like I said ports are just numerical identifier for network services or network application just saying okay we gave them different numbers. Protocol is the rules that you have to follow in order to transmit you know data in these network services. So you have to follow a certain rule for data to be transmitted. again an apartment door and then the rules that people have to follow in order to use the door that is what is referred to as ports and protocol.

So we have different categories of ports that falls within that first um you know first class which is well-known pots and we use them dayto-day we just don't know that we use them. So h I will begin with the very popular ones. I'll tell you their ports. I'll tell you their protocols. I'll tell you what they are used for.

Now I want you to also understand that normally in cyber security when it comes to doing interviews and all of that. I think I'd mentioned it in the past before that nobody gives you the full meaning of something in cyber security. Most times when you go for interview, they will just tell you the acronyms of things. They expect that you will know it. I'd done an interview for a secup engineering role before um and this particular question came out and what they were doing was they were telling me the protocols is mentioning the port.

So you should pay attention to this part. They usually ask it for entry level rules and the rest. So I'll begin from the very popular ones and I'll divide the board so that you can have an idea of what it looks like. So ports and the protocols. Protocols again they are rules.

So from the very beginning we have port 20 port 21. These two ports actually follow the protocol of file transfer protocol. So the name of the protocol for this port is file transfer protocol. And what does it do? So file sharing for you to be able to upload a file and receive a file.

That's what you know this rule is all about. So it's the rule that governs uploading a file and receiving a file you're downloading a file whatever you say it is. So these two ports are actually the ports that follow. So whenever sometimes when people try to you know see which port is open and you have this 2021 open that means FTP is open sort of. So what this video is um this this small clip is basically showing is my Windows PowerShell.

So I'm trying to show you what it means for a port to be open maybe over an IP or a domain and like I said previously that ports are like numerical identifier for network services. So I'd initially downloaded um installed rather end mapap and end map is usually used to check for open ports um over a network. So I install end map. So I'll just use the end map command to check like a random IP to see the ports that are open on this um you know on this IP as you can see on the screen. um 1680 170 is just a random IP and so I was able to check and then after running that command on PowerShell uh you can see that the ports that are open we have 135 you know we have 445 we have 139 net bios and and the rest so this is just to show you that you know you can visit ly see the ports that are open the protocol and the services that they have.

Don't forget that ports are numerically identified for network services and they like an entrance door into like a building while the protocol is the rules that will govern you know data transmission after you have entered that door and that door could open to so many things the so many things are the services. So again I try to check for google.com to see uh what ports are open over that domain. And as you can see there's port 80 over TCP. Uh TCP is just the remember the transport um protocol. So transmission control protocol and then there's port 443 also open.

So HTTP means communication over web unsecured. HTTPS means that communication is secured and I hope that helps. So for port 22, 22 is SSH and SSH is usually used for remote login. So I wanted to show you how SSH works. And this is me in my Git batch.

Um I had already had this multiple virtual machine already installed using vagrant. You would learn this as you know maybe as you go because I'm doing something around their setup. So that's why I have all of this set up already. But as you can see they are powered off and I want to bring them up. So um first I'm checking what is inside of the directory where I am right now and you can do that by using ls to just list what is inside which is not like the right command I should be using.

So I also want to check the status of the background. So I'm using a command called background global status just to see what is running inside of the virtual machine if there's any virtual machine running and which directory they are so that you know instead of me going about checking you know normally you go to document and go and check where your files are in this case I would be able to see the parts where they are and this is the part um online that I'm highlighting so I'll just pick one of it I'll copy one of those parts and then CD into them so that I can be exactly in the directory where the virtual machine exists. So I just CD into it. Once I cd into it, I would then bring it up. I will bring up the background machine itself.

As you can see when I showed you from the Oracle virtual box that they all powered off and so I will use the command background up to bring every one of them. As you can see, they are off. So to bring every one of them up, I'll use background up. And because it takes a while because it's a multi virtual machine setup. So it takes a while to bring everything up.

You know, I have database, I have web, I have application services, I have um rabbit MQ. So I'll just pause the video and then come back to it. So we are back to the next uh video uh where everything is up right now. All of the five virtual machines are up and then I want to SS as you can see they are running and I want to SSH into them and this is to show you that port SSH that I was trying to explain in the previous video what it means the access the remote access it means so I could get into the you know database through the database virtual machine just by using that background SSH into the database like I told you there are five of But I want to go into the database one. So I'm using background SSH so that you can understand what SSH means.

And then I'll be in and once I'm in I would even go to the root by using sudo I and then I'll be in the root. And um I think that's as simple as it can get. Other than that I don't want to complicate things for you guys. Yep. usually used for remote login.

We have port 23 which is called tnet. Tnet is actually an unsecured version of remote access. You can use it to access something remotely but it is not secured. It is not encrypted. They explained this part before that when something is not secured then it is traveling in a plain text.

So for example you are accessing something remotely but the communication is exposed out there. So an attacker can you know attack from anywhere because it is not encrypted. So it is an unsecured remote access. We have 23. We have 25 which I believe a lot of us are familiar with.

25 is called SMTP. So SMTP means simple mail transfer protocol. And this is the protocol that governs us receive no um sending out email not receiving sending out email. So when you click on your Gmail and you send out email this is the protocol that functions in you sending out email and then the email goes out. So it's called simple mail transfer protocol.

Like I said, this is secure shell. That's the full meaning of this. This is file transfer protocol. And like I explain what this is used for. 25.

We have um we have 53 which is DNS. So DNS is domain name services. And what this does is say for example I'm trying to browse on google.com. So you type in google.com normally and then there's a question of which IP is google.com. So how it works in back end is that you type in google.com.

This um protocol translates whatever you're typing into an IP and then returns to you the information you need. So when you type google.com what what you just see is that you see that platform with search engine and the rest. What this protocol is doing is translating that name into an IP, getting the resources and then returning it back to you. It transfers it. So that's why it's called domain name, you know, services.

That's the protocol. Um, another one would be a very popular one, port 80, which is HTTP. So HTTP is um hypertext transfer protocol and this is the one we use in browsing. So when you browse the internet and it is not secured. So this is the unsecured version of it.

We'll get to the point of the secured version of it which we also use. So the unsecured version of it is on port 80. When you see port 80 open it means that your browsing is in plain text. You're communicating over the internet over a web browser in plain text. It is not secured.

Whatever you're doing is not secured. Put your credit card and all of that into a detail into a website where you're browsing and it is on HTTP then it is not secured. So we also have one um we also have a very popular port 110 it's called it is called pop 3. So this pop three means host office protocol three. So what what does this do?

This actually retrieve email. So so receive for example it retrieves email from an email server. So um there is this and there's one more called IMAP. IMAP is on port 143. So IMAP.

So both of them actually retrieve email but the difference between both of them is that when an email is retrieved from PO 3 the email is deleted immediately from the server but from IMAP no there's a copy of the email on the server another difference that happens between both of them is that usually you can only access email with a single device for pop 3 but for IMAP you can access it from you know multiple devices like your laptop your tablet your phone you will still be able to see your received email but for POP 3 is usually for single devices and it's also popular anymore people don't use it like you know IMAP so usually people are using SMTP and IMAP so this for sending email and this for retrieving the email that you that you have received so 143 we have um what else we have 443 443 is the HTTPS so HTTPS the secured version of HTTP so when you're using the HTTPS usually you are supposed to see like a padlock on your browser to show that you know your um browsing is secured or the communication happening over you know whatever you're doing is secured. So this is you should be on you know port 443 usually. So these are the popular ones but I'm not um done yet and we still have like um couple of them that are left. We have um we have port 3389 which we call RDP. So RDP is is remote desktop protocol and usually it's like for Windows remote access.

So it functions with Windows people want to access remotely and all of that. This is the protocol that governs that remote access. We have port 3306 which is like my SQL is is my SQL actually but is used for my SQL database communication. So people who are familiar with database understand what this protocol mean. We also have this um 5432 is a postgra sorry I'm calling it SQL post SQL sometimes even call it SQL or SQL so it's usually for database these two are usually for database but you know why I'm specifically mentioning them is that sometime you can get them in exams you can get them in interview you can get them anywhere people can ask you so these are like you know database connected this is for remote access both for windows meion couple of popular ones also DNS and all of that.

So basically this is what I have for today regarding you know ports and protocol. And I would also still want to mention some some protocols that are not very that are not very connected. They are wild range. They are used by different ports. Things like TCP, things like UDP, things like ICMP.

So protocols. So we have TCP, we have UDP, we have ICMP, we have adment mentioned HTTP and HTTPS. I' mentioned what they are used for. We have FTP. I' mentioned FTP file transfer protocol or SFTP.

That's the secured version. And this secured version is also on a different port is not on the same port as this one, which is like 20 and 21. Um, what else? We have the one that deals with email like I mentioned before that is SMTP um 3 and IMAP. So I'm just trying to mention I've mentioned these three before I just wanted to point attention to this one.

So this one is transmission control protocol and I mentioned it in the last lesson that is usually what make sure that our messages are delivered accurately and completely. If you remember I mentioned so it's like a lot of um ports also travel over TCP like TCB IP. So I mentioned that this protocol is what determines that your message gets to where they need to be completely. And if you also remember in the lecture I was mentioning that it requires connection and it does something called three-way handshake. And I explain what that three-way handshake means.

That the first part is the scene that that's the synchronize. The second part is the scene act. That's the synchronize acknowledge and I will explain it. And the last part is the acknowledge. So again I mentioned what a client is.

I mentioned what a server is in the last lesson. So the synchronize is the client sending a message or like we said that on this um on this um at this stage where there is a transport in the transport layer is usually transferred as a segment. So let's say the client is sending sending a message to the server that you know are you ready to receive are you available to receive the server would return with sync and acknowledge like synchronize acknowledging that I'm ready to receive and then it will go back to the client and the client will acknowledge that yes I have gotten a message from the server the server is ready to receive a request from me and that's how this three-way handshake looks. I explained it better in the last lesson and this is all about TCP for UDP. They also mentioned that UDP is user inter protocol and that this protocol is connectionless doesn't have it doesn't have over any connection.

There is no certainty that your information is going to arrive accurately and completely. It's usually fast is fast and then is used for you know streaming of videos which we use for YouTube and and the rest of those um streaming um streaming platforms. Um for this one this one is a little bit new and this is internet control message protocol. This is usually used for ping. So when there is an error this is the protocol that handles you know pinging to know okay what is happening which device is active which one is down and the rest.

So usually they use it for ping generally um is internet control message protocol that's the full meaning and that's all we have for today on port and protocol. I'll see you next week. Thank you. [Music] Heat. Heat.

[Music]

---

## More in Networking

- Previous: [Computer Networking - Network Fundamentals & Components Explained!](2025-03-29-computer-networking-network-fundamentals-components-explaine.md)
- Next: [📡 IP Addressing \| IPv4 \| Dotted Decimal to Binary Conversion \| IP Classes](2025-04-12-ip-addressing-ipv4-dotted-decimal-to-binary-conversion-ip-cl.md)
