---
title: "📡 IP Addressing | IPv4 | Dotted Decimal to Binary Conversion | IP Classes"
date: 2025-04-12
video_id: 3_IV8pehhiw
url: https://www.youtube.com/watch?v=3_IV8pehhiw
series: "Networking"
tags: []
---

[Home](../../) | [All Networking videos](./)

# 📡 IP Addressing | IPv4 | Dotted Decimal to Binary Conversion | IP Classes

**Series:** Networking &nbsp; **Published:** 2025-04-12

[![Video thumbnail](https://img.youtube.com/vi/3_IV8pehhiw/hqdefault.jpg)](https://www.youtube.com/watch?v=3_IV8pehhiw)

[Watch on YouTube](https://www.youtube.com/watch?v=3_IV8pehhiw)

## Description

Welcome to our networking session where we break down the basics of IP Addressing in the simplest way possible!  
  
In this video, you'll learn:  
  
✅ What is an IP Address and why it matters  
✅ The structure of IPv4 addresses  
✅ How to convert a dotted decimal IP address to binary step-by-step  
✅ Explanation of IPv4 Class Types (Class A, B, C, D, E)  
  
Whether you're a beginner in computer networking, a student preparing for exams, or just brushing up your skills — this video will give you a clear and concise understanding of IPv4 addressing.  
  
🔔 Don't forget to LIKE 👍, SUBSCRIBE 🔔, and COMMENT 💬 if this video helped you!  
  
#IPAddressing #IPv4 #NetworkingBasics #BinaryConversion #ComputerNetworking #ClassA #ClassB #ClassC #Subnetting #techtutorials   
  
Follow us on X: https://x.com/latcwitht  
Follow us on Tiktok: https://www.tiktok.com/@latcwitht

## Chapters

- [00:00:00](https://www.youtube.com/watch?v=3_IV8pehhiw&t=0s) Introduction to IP addressing
- [00:08:36](https://www.youtube.com/watch?v=3_IV8pehhiw&t=516s) Binary conversion basics
- [00:09:34](https://www.youtube.com/watch?v=3_IV8pehhiw&t=574s) IPv4 classes and subnets
- [00:15:37](https://www.youtube.com/watch?v=3_IV8pehhiw&t=937s) Host vs network portions

## Transcript

[Music] Hi everyone, welcome to another episode of learn all things cyber with T. As I promised you last week, I said we'll be talking about IP addressing and subnetting this week. But as a stand because we need to take IP addressing slowly, people who are very familiar with networking knows that this is a very important topic and this is also a topic that some cyber related people try to avoid because it is hard. Um so we will be talking about IP addressing basic next week we'll take up the subnetting. So I would start um so when we say an IP address what do we mean by IP address?

So if you remember in the past um lessons that I taugh about OSI model I mentioned that when your devices are communicating with each other locally within your network they then they operating on layer two because they actually using a switch. If you remember that I was also explaining the difference between a switch and a hub that a switch is a smart hub. Now for IP addressing it is connected to layer 3 because this time your device wants to communicate with something outside of your network you know communicates with the internet outside of your network. So that's why we have IP addressing and it of course occurs at layer 3 which is the network layer of the OS. So what is IP addressing?

I'll give you a simple example so that you can understand what an IP address means. So I'll be writing a physical address of a house. So say Right? So this is an address, a full address of the house. This is the street name.

This is the house number. This is the room number of the person. This is a post code. This is the city. And this is the country.

So why am I writing a real address? Now say for example I live at this address. I don't live there but just in case you know that I live at this address and then somebody's trying to send me a package for example they need this full address to be able to get that package right to my doorstep. Now that is what an IP address means. An IP address means say your home address.

It's like a unique identifier that identifies a device on your network. Say for example you have like three devices on your network. They are going to have three different IP. There's a portion of the addressing that belongs to the network general that three of them will share and there's a portion that will belong to the host and when I mean host I think I've explained this before. So host is like your laptop.

So you have two laptops you know those are host you have a phone you have a tablet. So that's how IP address work. IP address works as if it's your home address that will deliver data. So I will break it and keep it simple. Say for example, you're trying to get to YouTube from your phone.

You you say, "Hey, internet, I need to get to YouTube." Now, what IP address does is that IP address is what that is is that address that helps the internet to deliver the right data back to your phone. So, because you wanted to check for YouTube, I mean, you won't get the results on five different laptop because they on your network, you'll get it directly to the phone from which you have actually sent out requests for this resource. Maybe you want to check a YouTube channel or you want to check a video. So that's how IP addressing works. And we have like different, you know, versions of them.

We have version four and we have version six. But I will be going into version six much later because it's the newer version. It's not a lot of people are not using it at the moment. But the version four is the one I think people are more familiar with and is the one that is actually common right now. So I'll be using the version four to explain how IP address looks like.

So we will go to IPv4 now IP4 and I'll give you an example of how an IP looks like an IPv4 looks like. Say for example 192 168 say for example.1.4. Now this is an example of an IP IPv4. This IPv4 you're seeing it's in the dotted decimal form. So dotted decimal form that you can read.

Now this particular IP actually contains octed like each of them is one octed one octed one octed one octed and each octed makes up of eight bytes. So one octed eight bytes. Now to explain this properly so you know that computer language is in binary. Now this is human readable language. For computer language we have things like ones and zeros.

When is on is one. when is off is zero. I think I explained this before when I was trying to explain I think the first layer of the OSI model. So now let's look into what the binary looks like. It's just an example.

Now to know what the binary looks like, you need like a table figure or something like that. And I will explain this order later. Say for example, we have one 1 * 2 you have two. 2 * 2 you have four. 4 m* 2 you have 8.

by 2 16 by 2 32 by 2 64 right by 2 you have 128 you don't need to crown this number you just need to know that it starts from one and we we are trying to dig out what the binary would look like so say for example you have 192 now to get what this 80 bytes looks like in binary form that's what I'm trying to explain so I want to show you the difference between the dotted decimal part of you know IP because you will need it when you go further in the line talking about class talking about subnetting and that's why I'm bringing it out basically. So see for example you have 192 so basically it's like ones and zero. So addition of one and you know that that makes up this number. So let's tackle this first octed it's 192. If you look at this number what which number would make up 192 it will be 128 and 64.

So the combination of them will make up 192. So I'll put one one and it's already complete because if you add it together it's 192. Now the rest will be 0 0 0 0 0. Now if I want to write the binary form of this 192 the binary form because you remember I told eight bytes actually so it's just in one decimal place but it's one octed each of them which makes 32 bytes as a whole because 8 * 4. So now for this we have 1 one 0 0 0 0 to make eight.

Can you see? So now if we're looking into what 168 would be. So 168 and remember each of these octates can go from number from 0 to 255. Now if you want to look at 168 let's look at it together. So once it say this plus this would give us 64 + 32 will give us 96 right?

Yes 96 or we can even take it from here and say 128 + 32 that's what that's 160 and then 8 I don't know if you understand 128 + 32 so 1 1 and then 1 the rest we put in zeros 0 0. So when you want to write 168 in binary form we are writing 1 0 1 0 1 0 0 0. I hope you understand what I'm trying to explain here. Now when it comes to dot one we already have one within this number. So one will just be one and the rest will be 0 0 0.

So 0 0 0 7 zeros then one four. We also already have four here. We put one. This one will change into zero because four is complete on its own. So we have 0 0 0 1 0 0.

So these are the differences between dotted decimal and the binary form of one of what an IPv4 looks like. I want you to understand this part because we would end up coming back to use it. So they usually call this like mathematics. I mean just mathematics. So when you understand this when you get to subleting it's easier for you to understand.

So I've added this image to further show you what it means to convert an IP address which is in dotted decimal to binary. As you can see the same numbers I wrote 1 2 4 8 16 32 and 64 and 128. So we're trying to convert this 17216.16.254.1. Again remember I said that for each octed the ranges can go from 0 to 255 and why we omit one is because um that particular one can be used for so um basically that particular um IP that you don't see is usually used for a broadcast address. So usually um IP ranges goes from 0 to 255.

And as you can see if you had up these uh numbers this 1 2 48 16 32 64 you'd also arrive at this um total number. So um let's quickly move to IPv4 class types. So we have different types of you know IPv4 addressing you know based on class we classify them based on their class type. Now I explain what that means but um in the early part of the video I was mentioning bite for some weird reason. So what I mean is actually bits.

So there's a difference between bits and by as you know bit is this binary form or data form that is always in ones and zeros. Byte is actually for you know a file type kind of thing like megabytes gigabytes. So this is different from this and this is usually addressed as you know small letter B while is usually big letter. So I just wanted to correct that part before we move on. Now remember I showed you what an example of an IP address you know looks like I was mentioning something around 192 168 4.1 that we used in the previous example.

Now based on class we have rules that classifies IP address. Now we have class A to E. Now I say what they mean. So they they classified based on their first octate value and which also classify their subnet. No which result into their subnet mask their default subnet mask and I will explain.

So now we have these values are not something you cram. I think you probably know it but if you're very familiar with home network you will notice that most of our home network are always around this class C actually. So usually the value of the first octate remember what I call the first octate this one remember I said each of them are octates eight bits each of them and I explained that using the binary format previously. So now from 1 to 127 usually belong to class A and because it belongs to class A you would know that the subnet mask for class A usually stays at you know 255 0 0 and what does this 25500 0 mean? You know I said that an IP can actually have the host part and the network part.

Now the network part just looks like um I can explain it in layman language. So say for example the next part is like our neighborhood where I'm living right now the neighborhood. The neighborhood would mean that from that address I showed you previously you know I showed you something like 32. So say people that are living in 25 to 30 we in the same neighborhood. We share that same street number but my room number is the one that actually make me unique from every other person.

So when I'm ready to receive a package package comes directly to me and not to any other person in that neighborhood. So the network part is like the neighborhood. So for your own devices, every device in your home network share the same network part. Say for example, every device will share 192, 168 and four, but your phone might take up one. Say for example, your laptop might take up two.

Your tablet might take up three. And that's because it's actually class C. And this is what I'm trying to explain. So now to distinguish between what is the host part and what is the network part for the network part. Now let's go back to binary and that's why I said it's good that I showed you the binary.

So using the binary the host part is usually the part that has the ones. So sorry the network part. So the network part are the part that have the ones while the host part are the part that have the zeros. So for class A now as you can see 255 if we try to add all those things we had together that 128 you know 64 326 will result in this eventually the total like I think 256 and 256 because one of it is always used for I think multiccast or something like that I'll double check and I'll add a fragment into the video. So this is the network part but because this part has zero zero is zero whether in binary or in doted decimal 0 is zero.

So this part is what the host can be. So if this is the part that the host can be then how many possible host can we have and this question usually come comes out in exam for those that writing certification. So it means that 256 another 256 multiply by another 256 and this is how we arrived at 16.7 million. So this whole part is where the host can you know take their numbers or identifiers from. Now for class B it begins from 128 to 19.

So when you see that the first octate is beginning from 128 or 129 till 191 then it belongs to class B. And for class B the default subnet mask is 255 25500. Again these are the ones these are the zero the network part that everybody will share like a neighborhood and then the host part where each device can actually pick their value from. And because we have only two parts two octets remember two octets that comprises of eight bits eight bits. So because we have this then we have 256 256 256 multiplied by each other would result in this.

And then the same thing goes for class C which is commonly used because most times in our home network we don't even need up to you know 256 host. We don't need up. How many devices are you using your on your local network or something that wants to connect to the internet? I'm not sure it's it's up to 256. So because of that the default subnet mask is 255 255 25 which is network and then the host takes this this part and for the class D usually it's those part of IP that are reserved or that people don't use it's not a regularly used um IP addressing and for E also exist but it's been reserved so nobody is using this at the moment or maybe for you know people in the military or whatever.

So to butress the point I was trying to make about binary notation of IP and you know the subnet mask because we will still eventually dive into subnetting. So as you can see you can see that you know the IP converted to binary the subnet mask exists as you can see from the image it is a class C kind of um IPv4. So because of that started because it started from 192 and you can see that the subnet the default subnet mask for class C is 255 255 255 0. It's just to buttress the point and every part that belongs to the ones when it comes to the subnet mask is where the host the network can exist and then the part that contains the zeros is where the host can exist. I hope to see you next week as we continue in IP addressing.

[Music]

---

## More in Networking

- Previous: [Computer Networking - Network Ports and Protocols](2025-04-05-computer-networking-network-ports-and-protocols.md)
- Next: [🧠 Subnetting & CIDR Notation Explained \| Master IP Addressing Like a Pro! 🌐.](2025-04-19-subnetting-cidr-notation-explained-master-ip-addressing-like.md)
