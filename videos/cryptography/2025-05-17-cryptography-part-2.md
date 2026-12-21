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

Hi everyone. Welcome to another episode on learn-out in cyber with tea. You know, when we started a series on cryptography, as opposed to explain a few concepts around that surrounds cryptographic analysis in the first video in the first week of the series. And then today we'll be looking more into some of those explanations and we'll wrap up the series on cryptography for the third week. And when we're wrapping it up, we'll be doing things that are related to real-life use case. You know, how is cryptography related to cryptocurrency? How is, you know, how we can, how we can understand it based on our day-to-day usage?

Because I know the topic can look a little bit abstract. So, but today I'd like to explain, you know, in the first week, I explained what cryptography means. And the three types of, you know, cryptographic algorithm, I explained the ashen function, the symmetric encryption, the asymmetric encryption. I was able to give a few explanations, but today I would also start from there and then we'll go further into the series. Basically, like I explained in the first week of the series, I explained that, okay, so we have cryptography, and then we have ashen, we have symmetric encryption, and we have asymmetric, symmetric encryption.

So now I'll give you further details. I was able to explain it when we did the first week, but I'll try to explain symmetric and asymmetric properly because it comes out all the time. I'd also explain something that we call digital signature. It's very important in cryptography. These are like the key things you need to know when you say you have read about cryptography. They expect you to know what symmetric and asymmetric actually mean. So, let's quickly look at symmetric. So, symmetric encryption. Now, what is symmetric encryption? We usually call it single key kind of encryption.

And what does it mean? Now, before I explain what it means, in cryptography, we usually have three characters. So, in cyber security, when we're explaining stuff, Charlie uses the name of people that are very closely used with the topic. So, basically, in cryptography, we have three characters. The first one is Alice, the second one is Bob, and the third one is Mallory. So who is Alice? Alice is like the sender. Bob is the receiver, and Mallory is the attacker. So, usually, when you have these three names in cryptography, you already know what they stand for.

So, for symmetric encryption, because it is a single key, as I was explaining in the first week. So, why symmetric encryption is not the best? It's not exactly very secure. It's because you only need a single key to encrypt and re-encrypt the file, the information you're trying to pass, the data and whatever it is. So, say, for example, you have a box that you closed. You need to send it to your friend. Now, your friend needs the same key. Maybe not exactly the key with you, but maybe you have a duplicate of the same key in order to open the box.

Say, for example, someone else has that key with them. They also will be able to open the box and read what is inside. And that's what symmetric encryption means. So, for symmetric encryption, Alice is the sender and Bob is the receiver. So, Alice needs to find a way to send the key to Bob so that Bob can also have this key. After sending the key to Bob, Alice would then encrypt that information or that file, let's say file. And then send it with a key with the same key. Send the ciphertext to Bob.

And then Bob will use the same key to re-encrypt the file. That's basically what symmetric encryption is. For asymmetric encryption, asymmetric encryption entails a pair of key as opposed to symmetric. Symmetric is always very fast. The speed is there, but asymmetric is a little slower because it entails, like, a pair of key. So, I already explained what Alice and Bob would do. So, let's say, for example, Alice wants to send a message to Bob using asymmetric encryption. Remember, I told you asymmetric would require a pair of key.

Now, the first thing that happens is that Bob would generate a pair of key. And this key will contain public and private key. So, public slash private key. Now, Bob will keep his private key to himself. It's private. I suppose we keep what is private. Now, Bob would publish his public key. Because Bob has published his public key, Alice would have it. And because Alice has the public key of Bob, who is the recipient or the receiver, Alice can then send a message to Bob, encrypt the message with Bob's public key. Remember, it's only Bob's public key that Alice has with her.

So, she'll send the key to Bob. And Bob is the only person with his private key. Bob is the only person that can encrypt this message that Alice is sending. Let's say, for example, Mallory. Like we mentioned, Mallory is the attacker, right? Now, let's say Mallory also has Bob's public key. Mallory can also see this message that Alice is sending. Mallory will not be able to de-encrypt it because Mallory does not have Bob's private key. You understand it. So, this is how asymmetric work. It takes a pair of key to be able to send a message.

Encrypt it. The sender encrypts with the public key of the recipient and the recipient, the authenticated recipient. Actually, the encrypt using their private key that has been generated initially, which was a pair. So, it's like the same pair. It's not like a different private key somewhere and a different public key. No. It's generated together. The public one was published. The private one was kept. The sender uses the public one to send a message to Bob. Bob would de-encrypt his own private key. Mallory would not be able to, even if Mallory has both information, because Mallory does not have the private key of Bob.

So, that's how asymmetric action works. So, for digital signature, like I said I was going to explain, digital signature is a combination of asymmetric encryption plus action. So, we have digital signature asymmetric plus action. Now, what's the function of digital signature? Why are we not using just asymmetric encryption, right? Digital signature actually helps two things. It helps to authenticate the sender and it also helps to preserve integrity. Remember, I mentioned that integrity is when the message you're sending is unchanged. It's all modified. Now, this does the authentication and ashing does the integrity part.

If you remember what I explained as authentication, that the identity of the person is actually confirmed. That's what authentication is all about. So, when the identity is confirmed, say for example, you're using your username and your password, you're entering into a system, you have your data on that system, so the system is checking does this person actually exist on our system and the system is giving response. Yes, they exist on our system, allow them to log in. That's what authentication is about. So, digital signature is a combination. Now, let's bring it back to using Bob and Alice.

So, what happens in the case Bob, Alice wants to send a message with a digital signature to Bob. So, this is Alice and this is Bob. Don't forget, we are referring to asymmetric encryption plus ashing. That's what digital signature is about. So, the first thing Alice is doing is to hash a message or a file or whatever it is. She's ashing the message and she's encrypting the message. So, encrypting the message with a signature. So, she encrypts the message with a signature using a private key. That's what she does.

So, in the pair that Alice generated, public and private, she would do make a signature that the message is actually from me with her own private key. She would have asked a message or a file or whatever it is. Now, she'll send the message to Bob. As she's sending the message to Bob, she's sending it alongside with a public key. You remember that public key, anybody can see public key, it can be public. So, she's sending it alongside with a public key. Now, when it gets to Bob, Bob will be trying to decrypt this message.

Decrypt the message with Alice's public key. Right? Now, while Bob is trying to decrypt this message with Alice's public key, Bob would generate a reference hash value. So, while decrypting this, there will be a reference hash value from your decryption. Now, once Bob has this reference hash value, Bob himself would compute an hash outside of this process. Once an hash is computed, Bob would compare this hash that is computed with the hash value that he got from Alice's message just to be sure that the message is correct and is actually from Alice.

Just to explain these parts further. So, let's say, for example, the message Alice is sending is yellow. For example, now, when Bob decrypts with Alice's public key, the reference hash value will be yellow. Bob will not believe this yellow yet. Bob would compute the hash for yellow. And once Bob could get what the hash is, then he will compare it with this and then he will be able to say that the hash value is the same. I hope you understand this. I'll quickly talk about who Certificate Authority is.

And after then, I'll just talk about a few terminologies that you might come across with cryptography. And with these few terminologies, we'll wrap up this episode. So, who is Certificate Authority? They're like a digital notary. So, say, for example, you go to a notary public. When you go to a notary public, notary public wants to see you while signing the documents, you are asking them to notarize. That's how it works. So, again, certificate authority are also like digital notary. So, it's like saying a company or a website is saying please trust our website because the public key attached to our website belongs to us.

It's actually certificate authority that would verify and be sure that they are the owner and they can be trusted. You know, when you go to that log sign, the log sign on the website and you click on it and they tell you, you know, certificate is trusted or something like that. That's the work of certificate authority. I just wanted to mention that on the site so that you have an idea. So, they check for this public key and be sure that, you know, the owners are actually the owners and can be trusted.

Now, I want to talk about a few terminologies when it comes to, you know, cryptography and we'll wrap it up at this end. And some of the terminologies, remember at first I mentioned something around Ashing and I mentioned that we have different types. We have the MD5, we have the SHA-1 which is not used at this moment and we have the SHA-2 and an example of SHA-2 will be SHA-256 and SHA-512. Now, let's just talk about a few terminologies when it comes to cryptography. And I had explained before to you that Ashing is just converting a word or a file or whatever it is to a fixed string or length of, you know, different character, words, number or whatever it is.

That's what Ash is. So, this is Ash. Now, Ash is a one-way function. You cannot reverse it. Say, for example, I decide to convert something like ELO into the hash of ELO. I cannot pick this now and then say I want to reverse it back to ELO. So, why this is so is because we use Ashing in password database. So, for some of you that are familiar with Password Manager, like LastPass, they usually store some of the passwords using Ash. Say, for example, you have your password as Peter is not the best password.

123, Ash. I want to store it in their database. They don't store it as this. They convert it to Ash and have it stored. Now, if an attacker gets hold of their database, the attacker will just be seeing Gibberish, different numbers, letter, combination. They won't be able to exactly see your password. And that's how Ash actually works. So, yes, that's how Ash works. And another terminology I would like to explain is salt or salting. Now, how does salt work? Remember I said something around ELO converting it to Ash, right?

Now, salt is just adding a random string to your password. It is very random. Like it's generated random string to your password before the Ashing. So, say, for example, I am using a specific password. My friend is using the same password. When salting occurs, this password are not saved the same. And this is what I mean. Let's say friend A is using ELO. And friend B is using ELO also. When salting is added, you know, random thing might be added like 2, 3, 4, 8, 7 to friend A.

1, 2, 7, 8, 9 can be added to friend B. And then before Ashing is done, this is another step away from Ashing that helps you to secure your data more in the database. So, or your password more in the database. So, if the Ashing of both passwords are done, they would come out the same. And this is the function of salting. Now, the last part of it is peppering, or pepper, or peppering, however way you want to call it. So, peppering, you know, I was mentioning that this could be password stored in database.

In the case of peppering, the difference is that peppering is not stored in the database. It is hidden somewhere in your code or in your environment. It is not stored where an attacker can easily have access to it. It is another layer of security that people had to parcel storage and the rest. So, I'll try to explain these three concepts in our day-to-day life. Say, for example, you're trying to make a pancake. So, trying to make a pancake is like the ash is the simple thing. You're making a pancake.

Now, you try to add salt to that pancake, for example. So, if I add salt to my pancake, and my friend is also making the same pancake with the same flour, added salt to it, it won't taste the same. It won't exactly taste the same because however way we are adding salt to it will be different. I might add more salt to it. She might add less salt. You know, it might be one ml salt less or something like that, or one, whatever, salt less than mine.

So, because of that, it will come out the same. It won't taste the same. It might be very close, but it won't taste the same. Now, what is peppering in this context? So, peppering is like saying, we are using a family recipe. Oh, I am using a secret family recipe to prepare my pancake. My friend is not using the family recipe to prepare the pancake. So, even if an attacker has the same quantity of sauce that I use, knows the same flour that I use. Without the family recipe, they would not be able to do it exactly the same.

So, if I have all of those and I have the secret family recipe that I am using, and my friend doesn't have the secret family recipe, that means my friend will not be able to do it according to that recipe. I will be able to do it according to the recipe. So, no matter what, even if the attacker has every other information, and they cannot really get into wherever it is stored, or because it is not stored on a database, they will be able to still get what you pass over.

I hope this helps.

---

## More in Cryptography

- Previous: [🔐 Cryptography for Beginners \| Simple Explanation of How It Works](2025-05-10-cryptography-for-beginners-simple-explanation-of-how-it-work.md)
- Next: [Cryptography part 3: Relationship between Cryptography and Cryptocurrency](2025-05-24-cryptography-part-3-relationship-between-cryptography-and-cr.md)
