---
title: "Cryptography part 3: Relationship between Cryptography and Cryptocurrency"
date: 2025-05-24
video_id: rHClm5p5BiA
url: https://www.youtube.com/watch?v=rHClm5p5BiA
series: "Cryptography"
tags: []
---

[Home](../../) | [All Cryptography videos](./)

# Cryptography part 3: Relationship between Cryptography and Cryptocurrency

**Series:** Cryptography &nbsp; **Published:** 2025-05-24

[![Video thumbnail](https://img.youtube.com/vi/rHClm5p5BiA/hqdefault.jpg)](https://www.youtube.com/watch?v=rHClm5p5BiA)

[Watch on YouTube](https://www.youtube.com/watch?v=rHClm5p5BiA)

## Description

🧠 Ever wondered how cryptocurrencies like Bitcoin and Ethereum stay secure without a central authority? The answer lies in one powerful word: Cryptography.  
  
In this video, we break down the relationship between cryptography and cryptocurrency, and dive into the fascinating world of Elliptic Curve Cryptography (ECC) — the math that makes your Bitcoin wallet possible.  
  
🔐 What you’ll learn:  
✅ How cryptography powers blockchain security  
✅ The difference between encryption and digital signatures in crypto  
✅ What Elliptic Curve Cryptography (ECC) is and why Bitcoin uses it  
✅ How private and public keys are generated and used  
✅ Why ECC is faster and more secure than older methods like RSA  
✅ Real-world examples of ECC in Bitcoin wallets and transactions  
  
📈 Whether you're new to cryptocurrency or want to understand the tech behind it, this video will help you connect the dots in simple, beginner-friendly terms.  
  
🔔 Like, share, and subscribe for more blockchain and cybersecurity insights every week!  
  
#Cryptography #Cryptocurrency #Bitcoin #ECC #BlockchainSecurity #PublicKeyCryptography #DigitalSignature #CryptoExplained

## Chapters

- [00:00:00](https://www.youtube.com/watch?v=rHClm5p5BiA&t=0s) Introduction to cryptography
- [00:01:20](https://www.youtube.com/watch?v=rHClm5p5BiA&t=80s) Asymmetric encryption and ECC
- [00:02:50](https://www.youtube.com/watch?v=rHClm5p5BiA&t=170s) Mathematical mechanics of ECC
- [00:05:09](https://www.youtube.com/watch?v=rHClm5p5BiA&t=309s) Bitcoin wallets and keys
- [00:07:29](https://www.youtube.com/watch?v=rHClm5p5BiA&t=449s) Passphrases and recovery
- [00:09:21](https://www.youtube.com/watch?v=rHClm5p5BiA&t=561s) Wallet types and key visibility
- [00:12:30](https://www.youtube.com/watch?v=rHClm5p5BiA&t=750s) Keyless and biometric security

## Transcript

Hi, everyone. Welcome to another episode on Linux in Cyber with tea. As I promised you that this week, we'll be wrapping up the series on cryptography. And today, I will be showing you one general use case how cryptography is connected to cryptocurrency. So, stay tuned. So, because I know that we have had previous two series on cryptography, I'll just be giving you a high-level overview of what we have discussed before and how we are going to merge it into what I have planned to discuss today. So, the plan is to discuss what we called elliptic curve cryptography.

And I'll tell you how the previous lesson matched into this one and how this elliptic curve is what is mostly used when it comes to cryptocurrency, like Bitcoin. So, you know, at the start of the lesson, we discussed that, you know, cryptography has like three different types of algorithm. We mentioned that ashen is there. We mentioned that symmetric encryption is there. And we mentioned the third part to be asymmetric encryption. Now, when I was discussing symmetric encryption, I mentioned that it's a single key kind of encryption where the sender and the receiver usually use one key to transfer information or file or data to one another.

And then I mentioned that for asymmetric, you need a pair of key, the public and the private. And if you remember properly, I gave an example as under symmetric to be this advanced encryption type of, you know, example, use case when it comes to symmetric. And for asymmetric, I'm not sure I mentioned that elliptic curve cryptography is an example under asymmetric because there's a production of a pair of keys. So, we have what we call ACC, elliptic curve cryptography. So, what is elliptic curve cryptography? It's just a kind of mathematical trick that uses a curve that helps you to secure your data, lock and unlock your data.

So, I told you that this cryptography is connected to cryptocurrency. As I mentioned about elliptic curve cryptography, I mentioned that it's one of the use case for asymmetric. Again, I didn't know if I mentioned that asymmetric could be referred to as PKI, usually called the public key. So, whenever you hear something like public key, you know they are referring to asymmetric. And one of the examples is this elliptic curve cryptography. Now, this is how the curve itself looks like. As you can see that every point here actually points to an XY position.

Say, for example, for B, we know that the YX value is here and then the Y value is here. So, every point that is X and Y actually follows the rule of this curve equation to eventually calculate it. I won't dive into it. It's a very complicated topic. People actually have to study something regarding algorithm and all the mathematical things regarding this curve. But, let's say, for example, we have a private key that is just generated through these equations. Say, let's pick a random key called 7.

Let's just say a random private key is 7. Now, to get the public key, every time we move in position around this curve from this private key would be public equals to 7 multiplied by g. So, private multiplied by a generator. And this generator could be any number as you move in position on the curve. But it is not possible if you don't have the private key. It is not possible for you to generate the public key from the public key. You need the public key first to be able to generate it.

And every addition you make on this curve is called point addition. When you add more points to yourself, it's actually called point doubling. And when you do it multiple times, it's called scalar multiplication. These are a little bit complicated part of cryptography. I won't dive so much into it. But I just want you to know that they exist. There's something called elliptic curve cryptography. It follows this equation. The curve looks this way and it takes some mathematical function in order to generate private key for you. And I would explain to you how this correlates to our day-to-day use case when it comes to cryptocurrency.

Like I said, I am trying to correlate our ECC, elliptic curve cryptography, relates to cryptocurrency, specifically Bitcoin. Now, I'll take it step by step, one step at a time. Now, when you get a Bitcoin wallet, when you try to create a Bitcoin wallet, the first thing that happens is that a private key is generated. That's the first thing that happens. You don't see this private key, right? You don't see it. Now, if for some wallet, they make it visible. For some, you don't see it. Now, the normal traditional ones, you barely see it.

I mean, for some of the wallet I have, you barely see it. Now, you generate this. And then, from this private key that is randomly generated for you, a public key is generated using ECC. Remember that formula I showed to you, that you can use it to generate public key because you have the private key that is randomly generated to you. Now, you have the public key. It is this public key that you send out to people. So, you know when people say, let me send you Bitcoin, send me your wallet address.

You're sending out the public key for them to send money to you and it gets to you. Now, they send it. So, how does this translate if I would explain it in simple terms? So, private key is like you have a pen. You have a pen. The pen is private to you. No one else can own the pen. Now, public key is like, say, your signature. You have used that pen to sign a signature. Now, everybody will see the signature you have signed. But you are the only person that owns the pen that can sign that signature.

And this is how it relates to each other. So, you have your private key randomly generated when you create a wallet. And then, public key is actually generated using this mathematical function of elliptic of cryptography. And when it's done, this is the address you send to people and it can send you money. And how has cryptography helped with Bitcoin transaction back and forth is to help with making sure that your transaction is secured. You have ownership over your transaction and it's also a decentralized kind of transaction path.

It's not centralized, so was a particular process. So, in case you're wondering that how does passphrase come into all of this, I know some of you have, like, 24 words passphrase that you use to secure your wallet. Now, you know I explained that there's a private key and there's a public key. A public key is what you send out. This is a passphrase, right? Now, this passphrase is what the wallet, you know, whoever it is, ownership, gives to you that whenever you have it, you can pull it.

They generate the private key. So, every transaction you do are actually signed off using your private key, even if it is not visible to you. They store it somewhere. So, sometimes when it's a thing you lost your application, whatever it is, they ask you for the passphrase. So, when you impute the passphrase, they use it to generate your private key, which is not usually visible to you in order for you to retrieve your wallet once again. Without the passphrase, you're not able to get this private key and you cannot have access back to your wallet.

So, this is how we work. So, for example, let's say that you cannot, you know, sign off a transaction like they cannot even attest it that you are the owner of that, you know, wallet or something. Then you're not able to sign off. You're not able to send anything to anybody without the generation of your private key. And the private key, it's not the same. The passphrase is actually different from private key. What it just does is, what you're putting your passphrase into the system, they are at the back end generating your private key to say, yes, this is the owner of the account because this is the only person that can have this private key.

And that's how it works when it comes to, you know, Bitcoin wallet. I already gave you a background of how cryptography can actually fit into cryptocurrency. Now, I'll wrap it up with this part. You know, I was saying that is your private key actually visible to you when it comes to cryptocurrency. Now it depends on the type of wallet that you're using. For some wallet, it is visible to you. For some, it is not visible to you. And I would also make mention of even some wallet that use something called keyless.

They don't even use key anymore, like your private key. They use other means. So let's say, for example, the ones that make your private key visible to you. So let's say private key visible. So we have wallet like Bitcoin call, call. We have things like Electrum and even paper wallet. In this type of wallet, you actually see your private key. And what it means for you is that they give you the full control. They also give you the full responsibility, the full responsibility to keep it because if the private key gets into the hand of, you know, Anaka or Anantaka, they can actually move your fund.

So for example, your passphrase actually gets into the hand of somebody that she don't have it. Now this experience in the past, I think it was 2022 or 2023, where, you know, at that point, I didn't also, I wasn't into cybersecurity. Like, cybersecurity has not been embedded into my personal life. That's all the time I was still like a beginner. I was in the basic level. And I stored some of my passphrase in my email address using the name they have. Okay. So let's say you want to store it.

You could change the name. And even if you change the name, there's a way they can find it. But you're not even supposed to store it online at all. It's supposed to be offline, kept safe and all of that. So with your passphrase, you see that it could use the passphrase to generate the private key and then get your money out. I was seeing all of the alerts of the Anaka removing my phone. I lost a lot of money around the time. So this is my own personal example.

And I'm saying that this is a risky private key. So when you have a private key, just easy access for them. Once they get a private key from you, they're able to move your phone and the system will recognize them as the owner of that, you know, cryptocurrency or Bitcoin or whatever you're storing with. So some of this will actually make you see them. And then some, it is invisible. So the ones that are invisible, we have an example like Coinbase. For people who are familiar with Coinbase, we have trust wallets for those who are very familiar with, quite familiar with trust wallet.

So for those who are familiar with trust wallet, this only gives you the passphrase that backs up your private key. It doesn't give you the private key. It gives you the seed or the passphrase. Some call it seed, like 12 seed or 24 seed or passphrase that helps you to back your private key. So in this case, it's a little bit mild because, maybe not exactly because if the person also gets your passphrase, they're able to have control over your phone. So these are like, you know, cases where it is visible or invisible.

Now, let's move also to traditional wallet and keyless wallet. I mean, I'm just calling it this way. Okay, again, traditional wallet will be using the private key. So, you know, the ones I mentioned before, all of them are using the private key. Some it is visible to the end user, some it is not visible to the end user. So, but in this case, where it is keyless, is the newest technology that, you know, all of these wallet, you know, whatever companies are using now, they don't actually need a key.

So, an example I will give is for people who use Binance. So Binance wallet right now is using something called keyless. So the keyless means that they can use something like your biometric to get into your account. So no one else would have the same biometric like you. They can use something like, you know, secure hardware models, in order to secure your phone and make sure you are the one, you know, using the phone instead of using key because they also believe that if an attacker lay hand on your key, they will be able to move your phone.

So, I think I've been able to do justice to the topic. If there's any more topic that I did not cover in cryptography, please put it in the comment section below and I'll walk through it. Thank you and see you next time.

---

## More in Cryptography

- Previous: [CRYPTOGRAPHY PART 2](2025-05-17-cryptography-part-2.md)
