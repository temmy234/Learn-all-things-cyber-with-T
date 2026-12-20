---
title: "🧠 Subnetting & CIDR Notation Explained | Master IP Addressing Like a Pro! 🌐."
date: 2025-04-19
video_id: lGiFXJB4d7E
url: https://www.youtube.com/watch?v=lGiFXJB4d7E
series: "Networking"
tags: []
---

[Home](../../) | [All Networking videos](./)

# 🧠 Subnetting & CIDR Notation Explained | Master IP Addressing Like a Pro! 🌐.

**Series:** Networking &nbsp; **Published:** 2025-04-19

[![Video thumbnail](https://img.youtube.com/vi/lGiFXJB4d7E/hqdefault.jpg)](https://www.youtube.com/watch?v=lGiFXJB4d7E)

[Watch on YouTube](https://www.youtube.com/watch?v=lGiFXJB4d7E)

## Description

Welcome to our deep-dive into one of the most essential topics in networking — Subnetting and CIDR Notation!  
  
In this video, you'll learn:  
  
✅ What subnetting is and why it’s used  
✅ How to divide a network into smaller, more efficient subnets  
✅ What CIDR (Classless Inter-Domain Routing) notation means  
✅ How to calculate subnets, subnet masks, and usable host IPs  
✅ Real-world examples to help everything click!  
  
Whether you're studying for networking exams like CCNA, learning IP addressing basics, or just trying to level up your networking game — this is the perfect video for you.  
  
💡 Don’t forget to LIKE, SUBSCRIBE, and COMMENT below with your questions or suggestions for our next networking topic!  
  
#Subnetting #CIDRNotation #IPaddressing #NetworkingBasics #CCNA #TechTutorial #CIDR #SubnetMask

## Chapters

- [00:00:00](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=0s) Introduction to subnetting
- [00:00:53](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=53s) IPv4 classes and CIDR
- [00:04:27](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=267s) Purpose of subnetting
- [00:05:48](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=348s) Classful subnet example
- [00:07:11](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=431s) Calculating a /25 subnet
- [00:11:52](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=712s) Dividing subnets and addresses
- [00:16:53](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=1013s) Advanced /26 subnet example
- [00:25:49](https://www.youtube.com/watch?v=lGiFXJB4d7E&t=1549s) Subnetting formula review

## Transcript

[Music] Hi everyone, welcome to today's lesson on learn all things cyber. As I promised that we'll be focusing on subnet today. You know last week we did something around IP addressing. We looked into what IPv4 is. We looked into simple mathematics calculation on how to distinguish you know how to convert from dotted decimal into binary format.

And today we'll be focusing on you know subnetting side notation. We would also look into few examples on how you can calculate your subnets on how you can know how many hosts are usable on how you can um also pick out the network address and the broadcast address. So stay tuned with me. [Music] So like I said that today we'll be looking into subnetting but before we go into subnetting I'd like to explain like simple them to you because last week we looked into um the classes of IPv4 classes of IPv4 and then we talked about how we have class A, class B, class C. We also mentioned a little bit about D and E which are kind of reserved like I said last week but we know what class A is, we know what class B is and we know what class C is.

I'll quickly refresh your brain so that you would um remember what I said last week about all these classes. We mentioned that the classes are distinguished by the first number the number of the first octate. And so we mentioned that for class A usually have it from 0 to 127. Class B we usually have it from 128 to 191. For class C we usually have it from 122 192 rather to 22 3.

As I mentioned that these are the ranges for the first updates that determines the class class A class B class C. Now I will quickly like to mention that we actually used to refer to this class as being classful and then the other part of it is classless. So these are classful and then we have the opposite of it that are not confined to a class as classless. So this brings us to what we call cider notation and so cy notation is classless inter domain. This is the routing.

So I would explain it I will show you so you understand. So for class A, if you remember, if you remember for class A, I mentioned that the default subnet mask for class A is usually like this 255 0 0. That's class A. For class B is 255.25.0.0. And for class C it's 255 zero.

So and if you remember properly that I told you that those with the ones are for the network part and those with the zeros are for the host part. So for class A, this is the network part. This is what the O can take up. The bits that the O can take up. For B, this is like the bits that the network can take up and this is like the bits that the host can take up.

For class C, this is the bit that the network can take up and this is the bit that the host can take up. Now when it comes to the side notation for these ones, they're like remember we said that every octet is like eight bits. So for class A the bits here is eight. This one the remaining part is 24 right? Remember the sum is 32 bits.

8 88 that's 32. So now the signal notation for A will be SL8. For B it will be SL16 and for C the popular C it will be SL24. I'm breaking it down a little bit so that you would understand. So this one for the classroom.

Now for the side notation you could have even IPs that are SL22 SL 27. So how then do we calculate the number of hosts and the number of you know the the number of bits for the host and the number of bits for the network. That's why I just briefly explain what this is about. Now I will pen this a little bit and we'll go to what is subnetting. So subnetting is like having a big network and you're trying to separate it into smaller network.

And why do we do this in subnetting in in networking? We do this because we wanted to have a clear path into the traffic of the network. Say for example, you know, we mention in class C that you have reusable um IPs that are like 254, but normally if you have like an home setup, home like home devices, maybe all of the devices you're using in the home are like 10. Why do you need 254? And this is the reason why we do you know subnetting also subnetting is really very good when it comes to security.

So for example, let's say all the floors in this house, you know, we have subnet division when it comes to the IPs that are being used in the home and everything like that. It's easy when there is a bridge to segregate or to isolate that part of the network instead of having the bridge go through the whole network. And this is why people use subnetting. I hope you understand this. So how does subnetting work when it comes to you know IP?

I would I would give you several examples also based on what we've talked about previously. So say for example works in real life you know how subnetting works how you can divide a large IP into subnets and you know finding the usable host um host IP from those subnets and you know removing the broadcast address one removing the network one. So let's begin from the simplest form that I taught you guys last last week. You know let's say we have an ID 192 168 you know 1 and zero. Normally if it's a class C you know we say something like the notation for class C is SL24.

So let's say / 24. What does this mean? This mean that um the subnet mask the default subnet mask would be 255 zero. That's what it means. And how does this you know zero come in place?

It means that all of this is for the network. This is for the host. So 24 bits for the network and 8 bits for the host. So this is why we have SL24. This is simple.

This is class 4. But then when we start to move to the ones that are not, you know, that are very um flexible when it comes to the number of IP they can take up. Then it becomes a little hard and this part also comes out in exam cuz they will ask you the total IP then they ask you the usable IP which is different. You know the total IP is always minus two to get the usable IP. So let's dive into those little bit difficult um example.

Please brace up. So let's say for example that this IP this IP before then have a slash of 25. How then do we calculate the network part? How do we calculate the not the host part? Remember I said that everything zeros is the network.

Everything ones is the network. Sorry I keep mixing up. Everything with one is the network. Everything with zeros are the host. So for this one um I will just take it step by step.

Now we have 255 then what are we supposed to put here? We don't know right now let's go back to our binary how we were calculating the binary part when it comes to subnet mask. Right? So we said that all of this is one one one one eight of it. And how did we arrive at this one?

Remember that number I wrote for you. 128 64 32 16 8 4 2 1. If you calculate all of this number together, it will result in this total. So we have you know everything is 1 1 1 1. That's how we arrive at 25.

And this is how I arrive at this one that we have. So we have the same here eight times. We have the same here eight times. Right? Now because this is no longer 24 we have an addition of one.

So when you are calculating it in this case you start from the beginning from your left hand side the way I wrote it. So to calculate what is slash 25 we would put one here and the rest will be zero because of course it's only one we need to make it 25 to add to the network part because you know the the the /25 is for the network. is for the bits of the neo. So in that case because this is one and this is 128 then we have dot 128. So this is the subnet mask for this IP with this side notation as opposed to if it's 24 then it's zero because the network is not eating into the host.

Now for in this case this is the right answer 1 0 0 0 0. So this is how it looks. Now how then do we calculate in this case how many host can we use? Remember we said um in the previous um classes that in the case where it is /24 then we have usable host that are like 254. Now we're saying in an apartment in a or in a department at work you want to segregate what HR is using from what finance is using from what payroll is using right that's that's the aim of subnetting.

So in that case in the case where we want to separate it that means we have to calculate the group we have to calculate usable um IP for each group and then get of course the network address and the broadcast address which is minus2. Now for this case we already have this now how then do we calculate the usable host we have don't forget we already have seven bits here for the host because out of the eight bit for this octed the network has taken a part of it. So we have seven bits. So in that case the total IP that can be used in this case is always equals to 2 raised to the power of the seven bits that is left. That's the total which is equals to 128.

You can calculate there's also another trick to calculate it. Once you know this the last update of the subnet you can easily say the total IP is equals to 255 256 rather minus the last update of the subnet mask rather and then you will get 128. So this is the total IP you can use um this is the total IP rather. Now the IP that you can use has to be the total IP minus 2 which will result in 126. And why do we have this 126?

Because for every group of subnets, you have to remove the IP that will be used by the network itself and then the IP that will be used for broadcast address. I was explaining what broadcast address was in the last lesson. Now let's with all of these small calculations we have already established the fact that we have 126 right so let's go back to how that look in real life right so we have this IP 192 168 1 and zero and we said we can use you know usable IPs that we have is 126 so in that case if we want to divide it into subnets so the subnet one would look like is for the network the network address itself it will take up the first IP which is 192 168 1 and 0 now because we said 126 right for usable host IP don't forget is the host we're trying to calculate now like your laptop your devices at home in the department all the laptops that people bring to work in that group so now the usable IP will be equals to [Music] 192.168.1 to so this is to 192 168.1 126 this is the last one because of 126 now the broadcast address for this group you know it's a subnet so we're calculating subnet for a particular group or maybe for a particular home appliances that you have so the broadcast address will take up the last part which is 192 168.1 127 and this is the total of that 128 that we have so 127 plus this is also one even though the last part is zero you understand that this is a single IP plus this one as a single IP plus 126 makes up 128 now that's not all this is just one subnet don't forget we said 126 right so at the end of the day. If you have 255 255 255 128, right? Our achievement is to get to use the last point which is 255, right?

To use this last octet and finish it. Now we are just at the first one. So the second set of subnets would look like this 192 the network will be 192 168.1. You remember We have the last one as 127 to make 128. So the next one will be 128.

This is the network one for the next subnet. Let's say this is for HR and we are trying to create the one for finance in this group. Now this is for the network. So the usable IP again let's calculate it. The usable IP will be equals to 192 168.1 129 to don't forget to 168.1 dot sorry dot I think um 2 54 if I'm not mistaken.

So the total between these two has to be 126. So I'll check if it's correct. Let me see minus this. This is um plus and then the broadcast address is the last one like we mentioned will now be 192 168.1.255 as I understand that networking is a little bit tough topic. I'm trying to you know break it down as simple as possible.

So I will just give a summary of what we just talked about. We're trying to break a big IP into subnet. And why do we do this in cyber security or in networking? We do it so that we can have a clear view into the network traffic. We do it because of security.

When there is a breach, then we can isolate quickly that group where the bridge is. Say for example, you're in a big company and there's a subnet group between the finance, the HR, the manufacturing department and all of those. If there is a bridge and they discover that the employee that you know that had the bridge on their laptop belong to a particular subnet they quickly isolate that subnet from the whole network instead of having to have problem with the whole network and this is the purpose of subnetting and I was trying to explain how that you know we could have IP for class A for class B for class C like I mentioning that for class A you know the ghost you can use like 16.7 million why would you need that amount of host for class B I think it's like you know 65,000 plus for class C it's 200 and something and because you might not even need as much you know host IP like that so subnet helps us to actually not waste IPs but rather restrict oursel to the usage of IP say for example you need 50 IP then you can stay on let's say 62 it makes sense than to go to class A and go and use 16.7 when you need 50 IP and this is what subnetting looks like and when you have question in security plus and the rest the calculation I just did is how it usually looks like you know they ask you look at this IP with the notation or whatever with the soft death mask try to calculate the usable IP or the total IP like I said total IP is always minus 2 to get the usable IP now I want to state a second example so that you have a better understanding of how it looks like so again I'll use the IP I used initially so 192 168 1 and zero initially we did 25 right and we said that 25 means one bit from that host octet region into the network region and I try to explain. So we need to do like um / 26 in this case. So what does 26 means?

The same thing we have 255 255 255 right dot we don't know what is supposed to be here. Now let's try to calculate what is supposed to be there. Again 128 64 32 168 421. Now 26 means that we have two in addition right two means one and one from the host into the network part. Now these other ones will be you know 0 0.

So what does this mean? The addition of these two which means 192. So in this case we would have 192. So how then do we calculate you know the total host from this is very simple like I said you know we already know that this is 26 and normally the whole um octed is supposed to result in 32 right so 32 - 26 we have six and to calculate the total host it's easy total host is equals to 6 right 2 raised to power 6 and then what does that give us that gives us 64 before right and you can even calculate it from here actually it's easy to calculate it from here also um you can calculate it by one moment so it's almost the same so we have this six of them six bytes you know if you don't want to calculate it through this please you can also calculate that we have six bytes that belongs to the host and then two raised to power that six bytes give you 64 this is the total um host IP that we can that we have now the ones that we can use So usable host IP will be equals to 64 minus 2. Remember we said this two belongs to the network address and the broadcast address.

So we have 62. Now this is the block size for every subnet. It means that for every division of subnet this is the maximum we can have. Remember the initial one we said the um you know the amount that we can have every subnet is um 126 right? This one is only 62 usable host IP that we can have per group.

Now how that works is that the higher you go with the network by the lesser usable IP you can use and the more subnet group you can have. I don't know if that makes sense now I'll go again. Now the higher network by bits rather that you can use the lesser the usable IP and the more subnet group that you can have. In this case where it was 126 you know the network bits was lesser the usable IP was more and we had just two group remember when I was putting the subnet together I was only able to calculate two group to get to 255. Remember the aim is to get this point to 255.

That's how to divide it. Now let's start with the division. Remember we have 62, right? 62 usable host IP. Now 62, right?

So the first subnet that we can have would look like this. This is network usable host IP and this is the broadcast address. So for the network we can have same way 162 168 1 and 0. The first IP always belongs to the network. Now for the usable one we can have 192 168 1.1 to so this this to means that the next one will be 192 168.1.2 192 168.13 192 to 192 168.1.62 62 remember and then this last one will be 192.168.1 63 right and all of this makes up that total 64 with the usable IP just 62 right we have done one group of subnet let's say this one belongs to I'm just using an example right so now let's go to the second one and this is how the Second one will look like it will be from here the network will take up 192 168.1.64.

This is the first one. Now the second one will be 192 168.1.65 to so the toe again also means that 65 667. So we are calculating it till it's 62. So the next one will be 192 2 168.1 dot this plus this will give us 127 right 126 in that case and the last one will be 120. So if you calculate everything together it will give you this 162 right and the last one will be 168 dot.1 dot 127.

This is another part. Don't forget we are trying to drive the last octet into 255. That's how to calculate the group. That's when you know you have arrived at the last group. Now let's say this one is musha, right?

I'm just writing those. So the next one will be 192 168.1 128. This is for the network. You can't use it for host. It belongs to the network.

Right? So the next one be 192 168.1 dot 129 to 192 168.1 dot now 62 again added to this it will be 71 right 62 no which is 190 if you write it out you discover you have 62 right so this last one the broadcast IP will be 192 168.1 191 one you remember we have not gotten to 255. So the the next group so let's say this one is um is what is by the way I'm from I grew up in so this is for right so the next one we have 192 168.1 192 this is for the network itself nobody can use it you can't use it for your laptop your laptop can be dynamically assigned this IP or even if you're doing it statically you can't do it you can't have the network IP so The next one will be 192 168.1 193 right 2 192 168 dot.1 let's add 62 to this it will be 55 it will be 55 right 255 so this is 254 if you write it out you discover 62 and then the glorious last one will be 168.1225 can you see so in this we can have four group so Let's assign the last one to be my 12. So as you can see we can separate this IB into first into four groups instead of using all of this you know at at once. What I mean is you know when we have 24 then you'll be needing you know at once to use all your 254 but instead of that you can actually have this flexible sil notation and use it to separate it into you know four different groups that can be used differently and you can also have a view into the security of each subnet you know you can isolate some part of the group and leave the others and all of that so I hope this class is not um too stressful for your brain it's tough I wouldn't lie But the question usually comes easy you know they can ask you they can give you this type of um IP with this /26 and ask you for the usable IP very simple just you know 32 is like the overall octed just minus 26 from this you have six so you have 2 raised to power 6 we give you the total IP minus 2 then that's the usable IP you don't even have to go through all of these those are the trick you know also I think I have another trick that when you want to know the range that you will have per each you know each subnet if they ask you what is the block size of each subnet it's very easy so to calculate the block size it will be 256 minus the value of the last octate in the subnet mask block it's that easy so I hope this um explains all that you need to know about subnetting see you next time thank Thank you.

[Music] Yeah. Heat. Heat. [Music]

---

## More in Networking

- Previous: [📡 IP Addressing \| IPv4 \| Dotted Decimal to Binary Conversion \| IP Classes](2025-04-12-ip-addressing-ipv4-dotted-decimal-to-binary-conversion-ip-cl.md)
- Next: [Comparison between private and public IP address \| Static & Dynamic IP \| Broadcast & Multicast](2025-04-26-comparison-between-private-and-public-ip-address-static-dyna.md)
