---
title: "Comparison between private and public IP address | Static & Dynamic IP | Broadcast & Multicast"
date: 2025-04-26
video_id: O8VJ3BPjsVI
url: https://www.youtube.com/watch?v=O8VJ3BPjsVI
series: "Networking"
tags: []
---

[Home](../../) | [All Networking videos](./)

# Comparison between private and public IP address | Static & Dynamic IP | Broadcast & Multicast

**Series:** Networking &nbsp; **Published:** 2025-04-26

[![Video thumbnail](https://img.youtube.com/vi/O8VJ3BPjsVI/hqdefault.jpg)](https://www.youtube.com/watch?v=O8VJ3BPjsVI)

[Watch on YouTube](https://www.youtube.com/watch?v=O8VJ3BPjsVI)

## Description

In this video, we break down the key networking concepts every beginner should know:  
  
🌐 Private vs Public IP Addresses  
→ Learn the difference between internal and internet-facing IPs, with simple examples.  
  
📌 Static vs Dynamic IP Addresses  
→ What’s the deal with changing IPs? We explain how devices get their IPs — and why it matters.  
  
📣 Broadcast vs Multicast Addresses  
→ Ever wondered how data is sent to everyone or just a specific group on a network? We’ve got you covered!  
  
Whether you’re studying for a networking exam, prepping for a cybersecurity career, or just curious how your Wi-Fi works — this video is for you!  
  
💬 Don’t forget to like, comment, and subscribe if you found this helpful!  
  
#NetworkingBasics #IPAddresses #Cybersecurity #TechExplained #ComputerNetworking #LearnNetworking

## Transcript

[Music] Hi everyone, welcome to another week on learn all things cyber with T. So it's been quite a tough ride from you know networking IP addressing IPv4 we we did a simple mathematics we also tried to convert the dotted decimal to binary we went into subnetting I talked about what side notation means and so this is the last part of you know the episodes on computer networking and I would like first of all to talk about the difference between a private IP and a public IP. So what is a private IP? They are IP that are usually reserved for your local network like the home like the office you know within the confine of you know communication within your network. They don't have to be routable from the outside.

So somebody cannot you know use any of these IPs to route to you from the outside through the internet. That's what private IP mean. And I would be sharing with you all of these ranges. And then public IP means everything outside of private IP. So you know I divided when we're talking about subnet mask we had this class A B C.

So within class A there are parts that are reserved for private IP ranges and within class B there are also some part that are reserved for you know private IP ranges and for class C we also have some part and so for class A we have this 10.0.0.02 10.2552 255255.255 and the side notation is this. So you remember I said that with this side notation you'll be able to know you know the type of usable IPs that you have. We have B also from 172.16.0.0 to 172.31 not.16 but to 31.255.255 and then this very popular one that we've been using as example 192.168.0.0 zero. These are like private IPs and again like I said no one can use can route to you from outside like through the internet and every other thing falls within the public IP and they usually assigned by the ISP internet service provider. I think I'd mentioned before in some of my videos what ISP means.

So because we have these two batches of IP, how then do we communicate with let's say you want to browse on google.com, how then can you use the IP of your device that have been assigned to your device to get this information through the internet. So this is the case where we have something that we call moment we call it N. So we have what we call NAT. So what is NAT? NAT is network address transmission.

So what does NAT do? public to private. So what does NAT do? Like I said, NAT is network address transmission. So let's say for example you're trying to browse what is google.com you know google.com on your laptop for example and your laptop has been assigned a private IP in your network and sometimes you can use something called DHCP to dynamically assign you IP or you can you know be assigned um statically and I would explain this further in the lesson.

So say for example your IP the private IP of your laptop is requesting information to get you know google.com the ISP assigns you a public IP. So it's this public ID that goes out to the server to the web server to get the information of what you need. the public IP have this information they send it back they send it back to the private IP before you get the information so let's say for example oh google.com you know/ get me a buyer or something like that on the internet is this public IP that will be visible your private IP will not be visible the public IP will get the information you need transfer it to the private IP before you get that information so your information this private IP is not supposed to be visible anywhere public and it's the same for workplaces also from the internet you're not supposed to be able to communicate without IP but from internet within the company communicate with each other. So I hope this explains um what is the difference between private and public IP. So after talking about private and public IP, I'd also like to mention that there's also something called static and dynamic IP and I'll explain it in a moment.

So what is static it? It's an English word. It means that something is permanently assigned. So it means for example a printer that needs to be reached constantly in an office or in a home. You can permanently assign an IP to the printer or to a server also.

You can permanently because the server needs to be reached at all time like you cannot afford to keep changing the IP of the server. So usually static IPs are assigned manually to devices. They are assigned manually you know manually assigned they are permanent. They don't change over time even if you you know restart things or anything they are permanently assigned and also um they are usually assigned to things like servers or network printers that needs to be reached constantly and you can't afford to keep changing you know their IP. Now what about dynamic?

It's the opposite of static. So dynamic IPs are the one that changes over time when you restart your router. you know they they usually change and it's it's good in a way that you don't have to manually you know enter in IP address for your devices. It's also good because it helps you to fight against IP conflict. Say for example, let's say your laptop.

Let's say your laptop is 192 168 maybe 16 and then your phone is 192 168.17. Your phone cannot take up 6 again because you already have it in your laptop and that's what the dynamically assigned IP does and is usually using something called DHCP. And so DHCP is dynamic host configuration protocol. They assign IP and they also they can also assign subnet mask and they temporarily assign like I said unlike the static one they can change over time like when you start your router or something like that you know the IP can reshuffle itself and change over time. So those are like the two difference between you know um static and dynamic IP.

I hope that explains it. So another part of IP that I would like to explain is also the difference between a a broadcast address and a multiccast address. So broadcast versus multiccast. So what is the difference between these two? Now for a broadcast address I will try to explain in a context of you know dayto-day.

So for example, I'm looking for somebody. Maybe the name of person is Steven for example. And I get into a room where we have like 20 people and I shouted Steven. Where is Steven? The 19 other people in that room don't need that information.

But because I needed to look for Steven and Steven needs to identify himself. So I'm screaming to every other person in the room. So what broadcast address does is that it broadcast an information to every device on a network. Say for example, I want to broadcast something to every device in my network. It's like my laptop will receive the notification, my phone will receive it, my smart TV will receive it and all of that.

That's for broadcast um um address. And the use case for broadcast address will be ARP request. What is ARP request? So ARP is address resolution protocol. And what ARP does is that it tries to look for a MAC address of a device by putting out the IP address.

Say for example, I want to get the MAC address on my laptop. I'll just say, hey, you know, I'll broadcast to everybody and say, oh, who has this IP address? Can you forward me your MAC address? That's what ARP request does. So again, it's a use case for broadcast.

It broadcast to every device on the network. show them the IP that it has and ask them to forward back their MAC address. So for multiccast, multiccast is like you know we could say it's similar to broadcast but in this case it doesn't broadcast to every device on the network but rather to a group. So for example if you are subscribed to a particular multiccast group then you get that information. Let's say five people is subscribed to a particular group you will get the information when a multiccast you know address sends out a message.

And the use case for this one is like you know streaming audio or video to a particular group in a network not to all the devices as opposed to broadcast in the network. And I hope this is um you know a better explanation for this. Now I'll quickly just talk about um loop back. So because you could also encounter loop back loop loop back in your exam or question. So there is this IP one we call it a loop back IP and what it does is it just communicates with yourself.

It's like saying hey how are you doing? I'm talking to myself and I'm addressing the question back to myself. So that's what loop back does. Developers usually use it to test their own software on their own machine and sometimes you can also use it to check if your network stacks are working. So I just decided to mention this just in case you come across it, you would also know that it exist and it's called loop address.

And I hope this video has been useful. See you next time. Thank you. [Music]

---

## More in Networking

- Previous: [🧠 Subnetting & CIDR Notation Explained \| Master IP Addressing Like a Pro! 🌐.](2025-04-19-subnetting-cidr-notation-explained-master-ip-addressing-like.md)
