---
title: "Phases of Incident Response - Part 2"
date: 2025-06-07
video_id: QruRoinkuiY
url: https://www.youtube.com/watch?v=QruRoinkuiY
series: "Incident Response"
tags: []
---

[Home](../../) | [All Incident Response videos](./)

# Phases of Incident Response - Part 2

**Series:** Incident Response &nbsp; **Published:** 2025-06-07

[![Video thumbnail](https://img.youtube.com/vi/QruRoinkuiY/hqdefault.jpg)](https://www.youtube.com/watch?v=QruRoinkuiY)

[Watch on YouTube](https://www.youtube.com/watch?v=QruRoinkuiY)

## Description

Understanding Identification, Containment, and Eradication in Incident Response   
  
Are you curious about how cybersecurity teams detect, stop, and eliminate cyber threats? In this video, we break down three critical phases of the Incident Response Lifecycle:  
  
🔍 Identification Phase (Detection and Analysis)  
Discover how security analysts detect potential threats, confirm incidents, and begin building a timeline of what went wrong — from suspicious logins to malware detection.  
  
🛡️ Containment Phase  
Learn how professionals quickly isolate affected systems to stop the spread of the attack — while keeping business operations running where possible.  
  
🧹 Eradication Phase  
Explore how security teams clean up after an incident by removing malware, closing vulnerabilities, and ensuring the attacker can’t come back.  
  
Whether you're a student, IT professional, or just cybersecurity student, this video simplifies these crucial steps using real-world examples and practical insights.  
  
🔐 Stay informed. Stay secure.  
👍 Like, 💬 Comment, and 🔔 Subscribe for more cybersecurity content!  
  
#CyberSecurity #IncidentResponse #Identification #Containment #Eradication #CyberAwareness #InfoSec

## Transcript

Hi everyone um welcome to another episode on learn all things in cyber with te like we started the series on incident response we are actually discussing the phases of incident response. So in the first series, you know, I went through all of the stages that we have uh from the preparation stage um to the identification stage that some people often refer to as detection and analysis, right? And then we went we also talked um briefly about um containment, eradication, recovery and post incident learning. So I I dived deep into the preparation stage in the first series and because of time we had to cut that video short. So today we'll be looking into the identification phase, the containment and the eradication.

That's what we'll be discussing today. So stay tuned. [Music] Like I said that also identification some people also refer to it as detection and analysis. Now what does the identification stage entails? It entails detecting the incident validating that it's really an incident.

If you remember at the beginning I was telling you that we need to distinguish whether it is security event or it is security incident. So we are validating that it's really an incident. It happens in this identification stage. We are classifying the incident and we are prioritizing it. So when when it comes to priority sometimes some people prioritize it by giving it a P1, a P2, P3, P4 priority of incident and sometimes some people classify it in some organization or some firm or some group they classify it as high, medium and low.

Now what are the key components of identification stage? Now there is a monitoring and detection mechanism. So in this case like I was mentioning before that in preparation stage you set up the same system like the um security information and events management system. Now what does this system do? This system aggregates logs logs from different sources from servers from firewall from endpoints.

It applies a correlation rules to detect suspicious activity. So for example, if somebody is trying to log into a system and then they are logging in with a wrong password, the same system would actually have had, you know, some rules that if they log in more than five times or something like that, they should, you know, their account should be should be on pause for a while. Pulse is like the the low-level English I can use in this case. So there are some rules that are put into the same tools for when there is suspicion activity or into other system where you collect the data into the same tool. So you apply you know some correlation tools that detect if there is a malicious activities you know also um you can also impute something around um IDS and IPS and if you remember from the beginning when I was mentioned so now in this identification this is where monitoring occurs you know we said in preparation you're just setting it up now in the identification stage you have to monitor so that you will know when there is an incident so in this case you can use the same tool for monitoring for monitoring for detection and you can also use IDS and IPS and what is IDS and IPS intrusion detection system and intrusion prevention system I defined this at the beginning of our videos where I said that detection system would only detect when there is a malicious activities but prevention system would detect and then prevent it from happening.

Why a security camera is very good that it detects when um an intruder comes into a compound, it doesn't stop the intruder from coming into the compound unlike a prevention system that actually stops the intruder from coming into an environment or something like that. We also have something called EDR, endpoint detection and response. It's also classified under monitoring which happens in the identification stage of incident response. So endpoint is is you know always used to monitor endpoint behaviors and like I said if you're new to cyber security I'd already defined what endpoints are your laptop your tabs you know things that end users use those are end points so to detect the activity while monitoring it we have also what we call the network detection and response it is becoming popular over time right now because it's used to check the um traffic for lateral movement for something called C2, command and control. So you're checking in the network to be sure that nothing is eating or nothing is moving around that shouldn't be in the system.

We also have you know um you know we have things like on ports that are being set by a company. So on pots is something that you use to set trap for attackers. You you use it to set trap for them. You watch what they do maybe in a sandbox to see what are the activities they are doing. You can also use this you know as a monitoring technique in identification.

So um also when it comes to detection we have so many things especially in this age of AI right now we have so many things that you can use to detect. You can do signature based detection is is still under identification. You can do anomaly based. So normally B means that you have like a baseline already that is set that this is how this should work and when there is something outside of that baseline then the system would detect that this might be an unusual activity and then you get an alert or notation that an unusual activity is happening in a system. You also have behavioral um analysis you know that also identify unusual sequence of action unusual behavior and stuff like that.

So in the incident validation stage, this is where the triage usually happen. Don't forget I'm still in the identification stage or phase of incident response. So there is incident triage where you analyze the alerts to also eliminate false positive because sometimes you're just getting um something that is not true. So false positive is that you're getting an alert to say that an incident might be occurring when in fact it is not occurring. And so you're also correlating whatever you have.

You're checking the alerts. You're using multiple data sources. You're also scoping the incident in this stage. You're scoping the incident. You're checking for the affected users or the affected system, the time frame, checking the time log of when it happened, when it happened.

And this is also in this case, it's also very important for every system to have this clock synchronization. Clock synchronization is very important. I mean it's beyond the scope of this this topic but clock synchronization would help you to know when something happened. Say a user clicked on something that dropped a malware into their end point. So it's also very important that the clock are in sync so that you know the timeline of when the event happened and in this case also you're checking for the indicator of compromise like what are you seeing that might have led to you know the incident the you know the movement or whatever is happening is this.

So for incident categorization you're checking is it an insider threat is it a denial of service you know all of these things is it social engineering fishing is it malware infection did somebody download malware into their system that might excfiltrate um data you're also prioritizing incident like I mentioned that you could prioritize based on you know high medium low or P1 P2 P3 P4 like I was saying when you develop an insulin response plan that you also classifying that what are the criteria that makes a P4 a P2 or what are the criteria that pushes a P2 into a P1 and then what happens when it's a P1 incident you know all of these would happen within identification and then you're notifying the relevant team or the relevant people that need to work on you know the incident or to escalate it sometimes you know sometimes the people who detect the incident are like the L1 sock and then they escalating it to L2 or L3 and it's it's also happening in this identification stage you collect evidence And at the end of the day, you do documentation. And that's how it is for identification stage of incident response. I'll be right [Music] back. Now, when it comes to containment, which is the next stage after identification, like I previously mentioned, containment is like an English word. You're trying to contain something from spreading, you know, from having a bigger impact than they already have.

You know, you're trying to isolate system. Say for example, something is damaged. You have a bowl of fruits in a basket and then a part, some part of it are damaged. Containment will mean that you're removing the part that are damaged so that they don't infect the parts that are not damaged. It's as simple as that.

Now, what you're doing in containment for incident response is that you're uing the activity of the attacker. you're preventing um data loss or for them to excfiltrate data. Immedately you see them in your system, the first thing you're doing is maybe isolating that system, isolating that endpoint so that they don't you know take out data or damage or cause you know issues for you. Now there are different types of containment. We have the short-term containment which is you know can be executed immediately the incident is confirmed.

It is quite designed to stop the damage immediately. You know you know someone press the button and then you hurt you know the activity related to that system or that you know end point or whatever it is you are um disconnecting it. Now for there are also long-term long-term containments are implemented after shortterm to allow for you know business continuity. Why investigative? shortterm will be something you would do so that you can still carry on your business as usual while you are trying to remediate the issue and stuff like that.

Let's look into what containment techniques are. What does containment really look like in real life? So one of the technique will be network isolation. So removing or restricting network access, you know, employing segmentation and blocking communication with known malicious, you know, domains, and sometimes it could be, you know, temporarily disabling an account, let's say a user account that clicked on a malware. The first thing you're doing is taking down that account.

That's one of the, you know, criteria, one of the techniques for containment. Sometimes you can enforce password reset. If you feel that if a system owner or a system admin feels that you know a password is compromised they can toggle on you know password resets for the person to actually get a new password um like that you can also monitor for you know login patterns when post lockdown something like that like if the person account comes up again you're monitoring to be sure that you know there's no malicious activity happening again you can quarantine system sometime you know you can move all the system to sandbox you know just to be sure that everything works well before you know recovering or before eradicating you know whatever has caused the incident. You can also use it to restrict some functionalities. If there are some functionalities that might even go deeper or some functionalities when it comes to admin accounts, you can also restrict it in the form of containment.

Um data loss prevention also activation just you know when you enforce data loss prevention then it is very hard to excfiltrate data and this is very particular um you know when it comes to financial institution. When it comes to financial institution, data loss prevention is very important because um an employee might decide as an insider threat might decide to exfiltrate data that contains the credit card numbers of customers and because if they and because of this they need to implement DLP data loss prevention policy and in this case when they want to um excfiltrate it the system will block them from doing so because the system the data prevention system would actually detect that that document contains sensitive data. And I hope this explains what um containment really [Music] means. So moving to the last um stage for this week which is the eradication stage of incident response. So like you know eradication is an English word.

It means complete removal. So when it comes to cyber security or incident response, it means complete removal of the root cause like the root cause the whatever causes the incident from the environment. So eliminating if it is a malicious code let's say an employee clicked on a code on a link and then it downloads a malicious code into their system. So in eradication there will be removal of this code. Um if it is unauthorized access you know removal of it if it is back door.

Back door is a way that attackers can get into our you know um our system through our code and sometimes it could occur when you give you our source your source code and things like that and also it could be different things. So the main thing about eradication is eliminating it completely. And the difference between containment and eradication is that containment will just temporarily stop the attacker from you know going further but it doesn't mean that it has been eradicated. You know attackers may regain access through back doors through some credentials when containment happen but through eradication it means that they outrightly out of the system and they cannot regain access into the system. H for containment also the root cause might not really be discovered by the time you are containing it but when it's eradication there is a full neutralized you know neutralized process before the system returns to production which is the rec the recovery part.

So what are the core components of eradication stage? We have the root cause analysis. So after reviewing the log you also try to trace the initial attack vector. How did the attacker come into the system? Is it through fishing email?

Is it through an unpatched system? You know, it could be different things. The techniques that they use, you know, whether they move laterally laterally in the system, confirmation of the scope, the timeline. This is everything that happens with root root cause analysis, which is one of the you know components of eradication stage and tools that can be used for this. You could use the same tool like we initially said that the SEM tool usually correlates logs.

You could use the EDR, the endpoint detection and um response. It could be the XDR. It could be forensic tools. It could be different things that are used in this stage to do the root cause analysis. And at some point also there would also be removal of the malware.

Like we said that eradication is the remover and then in this case you remove maybe the malicious executable if it's downloaded into your system. you could remove you know some some scripts some payloads in the system and also for eradication eradication part of eradication could also be the system adding or patching. So let's say for example the attacker got into the system through a vulnerability because the system is not patched or is not updated. So system patching system add adning rather could be a thing to you know use in an education stage also like implementation of security baseline. So what should be the baseline and for example you know this is a very watered down example but baseline could mean that what is the required password that anybody could not use anything less than the baseline and this is adding the system.

For example, you know, people can just put some kind of password that are related to their first name. And I'm sure some of us have this experience before when you try to login into a system or sign up um on on something and then you use a password that is related to your name and your son or your son name, the system will tell you that it is one of the you know password that would not be allowed because they can see the correlation. So this is part of system ad name because they believe that when an attacker want to brute force one of the first thing they are checking is if you use name of your dog your name the date of birth in order to use as a password. They can also enable application whitelisting just to be sure these are things that are acceptable on our system. These are the things that blacklist from our system.

They could also do key revocation. You know they could they could um you know if an attacker have access to credentials they could revoke and reset. Sometimes when they know that an attacker have even um access to your password they could click on you know reset password and then all password will be reset and all of those. So every part of this is in form of in um components of eradication and even when eradication is done there's also something called the threat you know oning post eradication. So when you eradicate you also want to check to be sure that everything is fine to do some proactive action to make sure that everything is fine and then we can move to the stage of returning the system back to normal that it was before the attack which is the stage of recovery and we'll be going into that for next week.

So see you next time. [Music]

---

## More in Incident Response

- Previous: [Phases of Incident Response - Part 1](2025-05-31-phases-of-incident-response-part-1.md)
- Next: [Phases of Incident Response - Part 3](2025-06-14-phases-of-incident-response-part-3.md)
