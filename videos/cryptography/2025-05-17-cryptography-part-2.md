---
title: "CRYPTOGRAPHY PART 2"
date: 2025-05-17
video_id: tOEB6x1jVic
url: https://www.youtube.com/watch?v=tOEB6x1jVic
series: "Cryptography"
tags: []
---

[Home](../../) | [All Cryptography videos](./)

# CRYPTOGRAPHY PART 2

**Series:** Cryptography &nbsp; **Published:** 2025-05-17

[![Video thumbnail](https://img.youtube.com/vi/tOEB6x1jVic/hqdefault.jpg)](https://www.youtube.com/watch?v=tOEB6x1jVic)

[Watch on YouTube](https://www.youtube.com/watch?v=tOEB6x1jVic)

## Description

🔐 Confused about encryption and security terms? In this video, we break down key cybersecurity concepts in simple, beginner-friendly language:  
  
✅ Symmetric Encryption – Learn how the same key is used to lock and unlock data, like a shared secret between friends.  
  
✅ Asymmetric Encryption – Discover how public and private keys work together to protect your data without ever sharing your private key.  
  
✅ Digital Signatures – Understand how these work like a digital fingerprint to prove who sent a message and that it wasn’t tampered with.  
  
✅ Hashing – See how data is transformed into a one-way “digital fingerprint” that can’t be reversed.  
  
✅ Salting & Peppering – Learn how these techniques make password storage much safer by defending against hackers and brute-force attacks.  
  
Whether you're a beginner learning cybersecurity or just want to understand how your data stays secure online — this video is for you!  
  
💡 Perfect for:  
  
Students  
  
Developers  
  
Cybersecurity beginners  
  
Anyone curious about how encryption and passwords work  
  
👍 Don’t forget to like, comment, and subscribe for more cybersecurity videos every week!  
  
🔔 Hit the bell icon so you never miss an upload!  
  
#CyberSecurity #Encryption #Hashing #DigitalSignature #DataProtection #CryptographyBasics #infosecurity

## Chapters

- [00:00:00](https://www.youtube.com/watch?v=tOEB6x1jVic&t=0s) Introduction to cryptography
- [00:02:17](https://www.youtube.com/watch?v=tOEB6x1jVic&t=137s) Symmetric encryption
- [00:04:57](https://www.youtube.com/watch?v=tOEB6x1jVic&t=297s) Asymmetric encryption
- [00:08:14](https://www.youtube.com/watch?v=tOEB6x1jVic&t=494s) Digital signatures
- [00:12:56](https://www.youtube.com/watch?v=tOEB6x1jVic&t=776s) Certificate authorities
- [00:14:11](https://www.youtube.com/watch?v=tOEB6x1jVic&t=851s) Hashing, salting, and peppering

## Transcript

Hi everyone, welcome to another episode on learn in cyber with T. You know when we started a series on cryptography I was able to explain few concepts around that surrounds cryptography crypto analysis in the first video in the first week of the series and then today we'll be looking more into some of those explanation and we would wrap up the um series on cryptography for the third week and when we are wrapping it up we'll be doing things that are related to real life use case you know how is cryptography related to cryptocurrency how it you know how we can how we can understand it based on our day-to-day usage because I know the topic can look a little bit abstract. So for today um I'd like to explain you know in the first week I explained what cryptography means the three types of you know cryptographic algorithm I explained the ashing function the symmetric encryption the asymmetric encryption I was able to give few explanation but today I would also start from there and then we'll go further into the series. [Music] Basically like I explained um in the first week of the series I explained that okay so we have cryptography and then we have we have ashen we have symmetric encryption and we have asymmetric symmetric encryption. So now I'll give further details.

I was able to explain it when we did the first week but I'll try to explain symmetric and asymmetric properly because it comes out all the time. I'd also explain something that we call digital signature. It's very important in cryptography. These are like the key things you need to know when you say you have read about cryptography. They expect you to know what symmetric and asymmetric actually mean.

So let's quickly look at symmetric. So symmetric encryption. Now what is symmetric encryption? We usually call it single key kind of encryption. And what does it mean?

Now before I explain what it means in cryptography, we usually have three characters. So in cyber security when we are explaining stuff usually use name of of people that are you know very um closely used with the topic. So basically in cryptography we have three characters. The first one is Alice. The second one is Bob and the third one is Mallalerie.

So who is Alice? Alice is like the sender. Bob is the receiver and Mallerie is the attacker. So usually when you have these three names in cryptography, you already know what they stand for. So for symmetric encryption because it is a single key as I was explaining in the first week.

So why symmetric encryption is not the best, it's not exactly very secured is because you only need a single key to encrypt and the encrypt file, the information you're trying to pass, the data, whatever it is. So say for example, you have a box that you closed, you needed to send it to your friend. Now your friend need the same key. maybe not exactly the key with you but maybe you have a duplicate of the same key in order to open the box. Say for example someone else's have that key with them they also will be able to open the box and read what is inside and that's what um symmetric encryption means.

So for symmetric encryption Alice is the sender and Bob is the receiver. So Alice need to find a way to send the key to Bob so that Bob can also have this key. After sending the key to Bob, Alice would then encrypt that information or that file let's say file and then send it with a key with the same key. send the cipher text to Bob and then Bob will use the same key to de encrypt the file. That's basically what symmetric encryption [Music] is for asymmetric um encryption.

Asymmetric encryption entails a pair of key as opposed to symmetric. Symmetric is always very fast. The speed is there. But asymmetric is a little slower because it entail like a pair of key. So I already explained what Alice and Bob who they are and who is.

So let's say for example Alice Alice wants to send a message to Bob using asymmetric encryption. Remember I told you asymmetric will require a pair of key. Now the first thing that happens is that Bob will generate a pair of [Music] key and this key will contain public and private key. So public/private key. Now Bob will keep his private key to himself.

It's private. I suppose keep what is private. Private. Now Bob would publish his public key because Bob has published his public key, Alice would have it. And because Alice has the public key of Bob who is the recipient or the receiver, Alice can then send a message to Bob encrypt the message with Bob's public key.

Remember, it's only Bob's public key that Alice have with her. So she'll send the um the key to Bob and Bob is the only person with his private key. Bob is the only person that can de enrypt this message that Alice is sending. Let's say for example Mallalerie like we mentioned who Mallerie is. Mallerie is the attacker right now.

Let's say Mallalerie also have Bobb's public key. Mallerie can also see this message that Alice is sending. Mallerie will not be able to de enrypt it because Mallerie does not have Bob's private key. You understand it? So this is how asymmetric work.

It takes a pair of key to be able to send a message encrypted. The sender encrypts with the public key of the recipient and the recipient the authenticated recipient. Actually they encrypt using their private key that has been you know generated initially which was a pair. So it's like a the same pair. It's not like a different private key somewhere and a different public key.

No, it was generated together. The public one was published. The private one was kept. The sender uses the public one to send a message to Bob. Bob would encrypt with his own private key.

Mallerie would not be able to even if Malory have both information because Mallerie does not have the private key of Bob. So that's what that's how asymmetric actually [Music] works. So for digital signature like I said I was going to explain digital signature is a combination of asymmetric encryption plus ashing. So we have digital signature asymmetric plus ashy. Now what's the function of digital signature?

Why why why are we not using just asymmetric encryption? Right? Digital signature actually helps two things. It helps to authenticate the sender and it also helps to preserve integrity. Remember I mentioned that integrity is when the message you're sending is unchanged is unmodified.

Now this does the [Music] authentication and ashen does the integrity part. If you remember what authentic what I explained as authentication that the identity of the person is is actually confirmed. That's what authentication is all about. So when the identity is confirmed say for example you're using your username and your password entering into a system. You have your data on that system.

So the system is checking does this person actually exist on our system and the system is giving response. Yes they exist on our system. Allow them to login. That's what authentication is about. So digital signature is a combination.

Now let's bring it back to using Bob and Alice. So what happens in the case Bob Alice wants to send a message with a digital signature to Bob. So this is Alice and this is Bob. Don't forget we are referring to asymmetric encryption plus hashing. That's what digital signature is about.

So the first thing Alice is doing is to hash a message or a file or whatever it is. She's ashing the message and she's encrypting the message. So encrypting the message with her signature. So she encrypts the message with a signature using our private key. That's what she does.

So in the pair that Ali generated public and private, she would do make a signature that the message is actually from me with her own private key. She would have asked a message or a file or whatever it is. Now she'll send the message to Bob. As she's sending the message to Bob, she's sending it alongside bit and public key. You remember that public key, anybody can see public key.

It can be public. show. She's sending it alongside with her public key. Now, when it gets to Bob, Bob will be trying to decrypt this message. Decrypt the message with Ali's public key.

Right now, while Bob is trying to decrypt this message with Ali's public key, Bob would generate a reference hash value. So while they encrypting this there will be a reference ash value from the old decryption. Now once Bob have this reference hash value Bob himself will compute an ash outside of this process. Once an ash is computed, Bob would compare this ash that is computed with the ash value that he got from Alice's message just to be sure that the message is correct and is actually from Alice. Just to explain this part further.

So let's say for example the message Alice is sending is hello for example. Now when when Bob the encrypt with Alice public key the reference ash value would be hello but Bob will not believe this hello yet Bob would compute the ash for hello and once Bob could get what the ash is then we compare it with this and then we'll be able to say that the ash value is the same. I hope you understand [Music] this. I'll quickly talk about who certificate authority is and after then I'll just talk about few terminologies that you might come across with cryptography and with these few terminologies we'll wrap up this episode. So mu is certificate authority.

They're like a digital notary. So say for example you go to a notary public. When you go to a notary public, notary public wants to see you while signing the documents you are asking them to notoriize. That's how it works. So again, certificate authority are also like digital notary.

So it's like saying a company or a website is saying please trust our website because the public key attached to our website belongs to us. It's actually certificate authority that would verify and be sure that they are the owner and they can be trusted. You know when you go to that lock sign the lock sign on website and you click on it and they tell you you know certificate is trusted or something like that. That's the work of certificate authority. I just wanted to mention that on the side so that you have an idea.

So they check for this public key and be sure that you know the owners are actually the owners and can be trusted. Now I want to talk about few terminologies when it comes to you know cryptography and we'll wrap it up at this end and some of the terminologies remember at first I mentioned something around ashing and I mentioned that we have different types we have the MD5 we have the SHA one which is not used at this moment and we have the SHA 2 and an example of SHA 2 would be SHA 256 and SHA 512 now let's just talk about few terminologies when it comes to cryptography and I explained before to you that hashing is just converting a word or a file or whatever it is to a fixed string or length of you know different character words number and whatever it is that's what ash is so this is ash now ash is a oneway function you cannot reverse it say for example I decide to convert something like hello into the hash of Hello. I cannot pick this now and then say I want to reverse it back to L to to L. So why this is so is because we use ashen in password database. So for some of you that have um are familiar with password manager like last pass.

They usually store some of the password using ash. Say for example you have your password as Peter is not the best password. 1 2 3 ash and you want to store it in their database. They don't store it as this. They convert it to ash and have it stored.

Now if an attacker gets hold of their database, the attacker will just be seeing gibbish different numbers, letter combination, they won't be able to exactly see your password. And that's how ash actually works. So um yes that's how ash works and another terminology I would like to explain is salt or salting. Now how does salt work? Remember I said something around hello converting it to ash right now salt is just um adding a random string to your password.

It is very random like it's generated random string to your password before the ashing. So say for example I am using a specific password my friend is using the same password when sorting occurs this password are not saved the same and this is what I mean let's say friend A is using hello and friend B is using hello also when something is added you know random thing might be added like 2 3 4 8 7 to friend hey 1 2 7 8 nine can be added to friend B and then before ashing is done. This is another step away from ashing that helps you to secure your data more in the database. So or your password more in the database. So if the ashing of both um password are done they would come out the same and this is the function of salting.

Now the last part of it is pepper or pepper or pepper however way you want to call it. So pepperine you know I was mentioning that this could be password stored in database. In the case of pepperine the difference is that pepperine is not stored in the database. It is hidden somewhere in your code or your environment. It is not stored where an attacker can easily have access to it.

It is another layer of you know security that people had to you know pass storage and the rest. So I'll try to explain these three concepts in our day-to-day life. Say for example you're trying to make a pancake. So trying to make a pancake is like the ash is a simple thing. You're making a pancake.

Now you try to add salt to that pancake for example. So if I add salt to my pancake and my friend is also making the same pancake with the same flour added salt to it, it won't taste the same. It won't exactly taste the same because however way we are adding salt to it will be different. I might add more salt to it. She might add less salt.

you know it might be 1 ml salt less or something like that or one whatever salt left um um less than mine so because of that it won't come out the same it won't taste the same it might be very close but it won't taste the same now what is pepperin in this context so pepperin is like saying we are using a family recipe or I am using a family a secret family recipe to prepare my pancake my friend is not using the family recipe to prepare the pancake so we even If an attacker have the same quantity of salt that I use, knows the same flaw that I use. Without the family recipe, they would not be able to do it exactly the same. So, if I have all of those and I have the secret family recipe that I'm using and my friend doesn't have the secret family recipe. That means my friend will not be able to do it according to that recipe. I will be able to do it according to the recipe.

So no matter what, even if the attacker have every other information and they cannot really get into wherever it is stored or because it's not stored on the database, they won't be able to still get what your password. I hope this helps. [Music]

---

## More in Cryptography

- Previous: [🔐 Cryptography for Beginners \| Simple Explanation of How It Works](2025-05-10-cryptography-for-beginners-simple-explanation-of-how-it-work.md)
- Next: [Cryptography part 3: Relationship between Cryptography and Cryptocurrency](2025-05-24-cryptography-part-3-relationship-between-cryptography-and-cr.md)
