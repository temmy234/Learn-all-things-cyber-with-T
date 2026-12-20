---
title: "Phases of Incident Response - Part 3"
date: 2025-06-14
video_id: fdf1f5-pRuI
url: https://www.youtube.com/watch?v=fdf1f5-pRuI
series: "Incident Response"
tags: []
---

[Home](../../) | [All Incident Response videos](./)

# Phases of Incident Response - Part 3

**Series:** Incident Response &nbsp; **Published:** 2025-06-14

[![Video thumbnail](https://img.youtube.com/vi/fdf1f5-pRuI/hqdefault.jpg)](https://www.youtube.com/watch?v=fdf1f5-pRuI)

[Watch on YouTube](https://www.youtube.com/watch?v=fdf1f5-pRuI)

## Description

Welcome back to our Incident Response series! In this episode, we dive deep into the Recovery and Lessons Learned phases—two of the most crucial yet often overlooked stages in effective cybersecurity incident handling.  
  
💡 What You’ll Learn:  
  
Key goals of the Recovery phase: restoring systems, verifying integrity, and preventing reinfection.  
  
Best practices for safely bringing systems back online after an attack.  
  
The importance of post-incident reviews and root cause analysis.  
  
How to document findings and improve future response plans.  
  
Building a feedback loop to enhance your organization's cybersecurity posture.  
  
📘 Whether you’re a cybersecurity professional, IT team member, or just passionate about security, this video will help you understand how to bounce back stronger after a breach and turn incidents into learning opportunities.  
  
🔔 Don’t forget to like, subscribe, and hit the notification bell for more cybersecurity insights and training content.  
  
#IncidentResponse #CyberSecurity #Recovery #LessonsLearned #IRPhases #PostBreach #SecurityAwareness #ITSecurity #RootCauseAnalysis

## Transcript

Hi everyone. So welcome to another episode on the series of incident response. Um as you can remember at the beginning of the series I mentioned that we'll be having three classes for this series on incident response. You know we started with defining the difference between events and incidents and then we move slowly to the phases of incident response and we started with what preparation stage is. We move slowly to identification stage which other people could refer to as detection and analysis and then we move to containment to eradication and then today we'll be discussing recovery stage of incident response and afterwards post incident learning or lesson learned that's you know you could be called either of the two and then I would share my screen and show you 10 different questions that likely would come up when it comes to incident response either on IC square CC or on Compia security plus.

So stay tuned. [Music] So as I mentioned uh we'll be looking into recovery today and post incident lessons or learnings or something like that or lesson learn. What is the recovery stage of incident response? Like it's an English word. It's the stage where you recover all of the system that have been damaged by the incident or compromised by the incident.

All of these you know system server whatever it is that has been damaged. This is the stage where you then have to recover them. So what if we would say what the goal of you know recovery stage is it is to restore the system and operation back to normal after an incident safely and securely. That two words are actually very important safely and securely restoring them. So during the recovery stage there are so many activities that happen.

It is in this stage that you you know we've talked about eradication which is the stage before recovery. But by recovery you should have eradicated the threat. Whatever has caused the incident you should have removed it. Ensure that the back doors are removed. Ensure that you have blocked all the malware.

Then in this stage you're restoring back. you're reinstalling, you're rebuilding compromised machine, um you're restoring from backups. And that's why I would also like to point out that backup is very important. This is also another topic that we might dive into which is called, you know, business continuity and disaster recovery. Usually for ISC square, it's one of the domains they put together incident response, business continuity, and disaster recovery because you cannot talk about one without talking about the other.

So it might also be a topic that I'll be willing to explore. Also in recovery stage there's a monitoring for you know in case of residual issues in case you know you are not able to see everything. You're monitoring you're checking your IPS and your IDS. By now if you're watching my video you should already know what IPS and IDS is. You're checking your logs from your SIM tools.

You should also already know what a SEM tool is. You're checking if the attacker is still in the system or not. In this stage also you're testing and validating you know before going back online you are ensuring that everything is working because recovery means recovery. Recovery means you're back to where you were before the incident happened. That's recovery.

It's different from containment. Containment can be just you know temporarily stopping it or temporarily removing the machine or whatever it is or temporary temporarily removing the user account. Eradication might mean okay we are taking it out the root cause but recovery means you're bringing yourself back online as if the incident never happened. An example could mean that let's say your house was broken into now after kicking out the intruder or whatever it is. Recovery will mean that you're back to normal in your house and you're watching for signs of trouble.

You're not back and then not watchful but in recovery stage you're also watching you're testing. you're validating to be sure that everything is normal and that the attacker is not within the system anymore. Now, what about lesson learned? So, in this stage of lesson learn, you are trying to improve the security posture, security policies. You're sitting down and trying to understand what really happened.

Why did it happen? Was it negligence on the part of somebody? Was it that a particular vulnerability was not patched? Was it that you know it was an insider threat that somebody excfiltrates you know data from the system lesson learned you you know there it entails series of meetings where people will see it and understand what happened how was it detected you know it could also be something you want to add back to the incident response plan. If you remember at the beginning of the series I mentioned that there is a documentation that has to be done during the preparation stage which is called the incident response plan.

this plan. You could come back to this plan again during lesson learn where you put some of the things you have learned. You modifi you could modify this plan to fit in into some of things you have learned. So during the lesson learn you're asking what happened? How was it detected?

What went well? What didn't? How long did every stage also take? You're also checking this part. You know you know are the teams working and collaborating properly?

you know is everybody's hand on deck during the you know the eradication the containment and the rest you're documenting everything documentation in security is very important I need to mention this part documentation is like one of the most important things in security you also remember I was talking about clock synchronization when I was explaining that it's very important that your clock is in sync because when an incident happen then they could track the timeline whichever time zone you're using they'll be able to detect X when you know maybe something an intruder sent you or an attacker sent you a malware you know a malware code or something and it drops into your system or whatever it is they able to know okay came in 11:19 a.m. or something like that. So documentation is very important. So in lesson learn the timeline of the incident that happened the tools that were used how the evidence was collected. Evidence collection is also very important in security.

There is an order for for which evidence has to be collected when it comes to okay let's say endpoint let's say your laptop there is what you need to store first before the other because some of those things are very volatile and could leave the system. So it is important that you store them quickly before others. And in one of the questions I'll be showing you will see um you know one of the questions stating what is volatile and what should be stored early communication steps also like I mentioned previously during preparation stage you're putting the team together and this team might entail people in legal people in communication because if an incident happen and you have to communicate it to your customer let's say for for example a bank you needed to communicate to your customers that an attacker actually excfiltrates their data your coms team have to deal with it. A normal bank staff cannot just go about you know go to their friends and say oh we have an incident in the bank and then you know data has are collected. It could escalate, you know, the customer could blow it up and say, you know, we thought you could protect pro protect our data, our finances.

How did an attacker get into your system? They could get to the media. So that's why comm's team are also part of this team that you put together. So the communication steps you took have to actually also be documented that you know when the incident happened, who did you go to first and also I mentioned previously about regulators. So in case where it is you know data privacy breach there's a 72 hours time frame where you need to you know reach out to the GDPR regulators in the case of NIS to is 24 hours once the incident is actually detected and you have agreed that yes it is a security incident then the regulators have to be reach out to based on the time frame they laid out and these have to be also documented.

Updating of security measures also happen um you know around around um post lesson learn you already know his vulnerability is patched but you also know for the future that okay we need to constantly patch this if you need to improve something if you need to train employee more it's part of part of your lesson learned. So if you need to give them if if the incident happened with an employee clicking on a link or something then if you need to train them more you need to document it that oh you need to train you know this particular employee you need to also improve incident response plan like I mentioned before the incident itself helps you to understand the initial plan that is done during preparation is just for you to have an overview of what it should be like the tabletop exercise is not exactly the incident but when the incident happened whatever you learn during the incident is what you also document for your post incident learning and I hope this is well explanatory when it comes to you know all the faces of incident response. So the next part you will see is me showing you the questions and I'll be explaining the questions also um as we go along. [Music] As you can see from my screen, um these are questions that I brought out that you know can help you understand uh sec um incident response questions. I just pulled the question and of course the answers are there but I would also like to explain further based on the classes we've had.

So um the first question is which of the following is the first phase of insulin response process. If you have been following the series from the beginning, you would already know is preparation stage which is followed by you know detection and analysis followed by containment followed by eradication followed by recovery and then lesson learn as you can see detection and analysis come after the organization has prepared through documentation team setup and tools and that's what I said in the first uh series that we did. An employee reports a suspicious email that appears to be a fishing attempt. What is the most appropriate next step? The most appropriate next step is not to report it as a spam.

Spam is different from a fishing email. Run a full antivirus scan on the user system. That's not the first thing to do. Escalate the event to the incident response team for analysis. That's the first thing to do.

Block the sender domain and the firewall. No. Allow the incident response team to analyze and say if it is an incident. You know I mentioned because of the cases of false positive I mentioned that you'd allow them to say whether it is just an event a false positive or it is actually an incident and that's when you know you have to swing into action to know whether it's a priority one or two or whatever it is type of incident. Now the third question is which phase of incident response involve verifying that system are functioning normally and monitoring them for your cores.

It is recovery. I just mentioned it in this video that you know you need to verify if they actually running normally even after you have done eradication removing the root cause. Recovery is where you verify and monitor for reoccurrence. Containment is just the temporary solution to contain the situation so that it doesn't spread and then lesson learn is putting together what you have learned during the incident. Now for number four they says and the question says during containment which of the following action is appropriate power off all affected system immediately and that's not the right one capture volatile memory and isolate system from the network and that's the right one but I would explain further delete all malware actifact to prevent spreading begin legal notification and PR handling now from the first one you shouldn't power off immediately because you might lose some data Capture the volatile memory and isolate system from network.

This is the right one but I'll come back to B. Now delete all malware active to prevent um spreading. You might delete it but the attacker might have gone into other places in the system and you might not be able to capture it fully until you understand it. Now begin legal notification and PR handling. That's not you know the first thing to begin.

You still need to be sure of what you're doing first before you start, you know, dealing with how to communicate, how what does the law say about it. Even though based on the law, once you detect it is an incident and that's the point of identification, you should contact regulators. That's um how it should be done. Now based on the the option that is correct, capture volatile memory and isolate system from the network. I might not have spoken a lot about this but there is something in um incident response that is called order of volatility.

Now what does that mean? It means that when you're collecting security evidence it is important to follow the order of volatility especially when you're collecting something from you know a a laptop or something like that. So the first thing you should collect evidence from is the CPU and the register content. That's the first thing. The second thing is the routing table.

And this is because these are where the data can easily disappear. So the second one is the routing table. Then the third one is the memory the RAM. The sec the the fourth one is the temporary file. The fifth one is the data on hard disk.

The sixth one is remotely logged data and the last one is data on archival media. So in the order by which you can quickly lose this data this is the order you should collect you know the evidences that's why they say capture volatile memory. So from the first down to se um to the seventh that's um you know the volatility is reducing that's why we call it order of volatility. Now uh for number five what is primary objective of lesson learned. You know as we said you have learned your lesson in order to prevent future incidents.

That's why you're learning the lesson. Strengthen the control, you know, work on your security policies. Work on, you know, whatever you need to work on to make sure that the incident doesn't occur again. That is the main aim. It is not to produce legal case or forensic for HR action or conduct employee disciplinary measures.

It could happen in lesson learn. But that's not the primary objective. As you can see in the question, it says the primary objective of lesson learned. And now uh six says which which of the following is more likely to be included in a in an incident response plan? We have the Obas firewall rule steps to rebuild compromise system IP addresses of known attackers risk rating for all server steps to rebuild compromise system.

That is what we should have in you know incident response plan. It should be how to bring the system back. We don't need firewall rules in incident response plan as a document. Now what is the purpose of chain of custody document? I also did not mention what chain of custody documents is.

So chain of custody document is a document that makes sure that everybody that has touched an evidence is able to you know they did not compromise the the evidence. So if I am you know miss A and I touch the document it should put it in a way that I've not compromised it and you know it could be checked that it wasn't compromised and when Mr. B gets there she actually meets it how it should be. So the options are to apply business contingency plan to ensure that all files are encrypted during transit to track possession of evidence throughout its handling because for chain of custody sometimes it is required in court of law to make sure that the possession of evidence is tracked throughout its handling and it happens even in the forces not just in security. It happens that when the evidences are compromised then they will not be allowed in the court of law because they'll say it has been tampered with.

So it's the same also in security chain of custody you cannot afford to have it tampered with or else it will not be you know acceptable in the court of law. Now number eight after a malware attack has been contained which of following is the best next step? Now collect system logs from surrounding uh systems. Uh rebuild the system and return them back to operation. Identify and remove the root cause.

Notify customer. Look at the question proper after a malware attack has been contained. Containment. So the next step is to eradicate which is removing the root cause of the malware. If you think about the questions very well, they are very simple questions.

Which of the following is the most volatile and should be collected first during a forensic? It's the RAM in that order. You know the CPU is not there. The next one also is not there. The RAM which is third one is the most volatile in this options.

In this option is the most volatile event log could be remotely logged data is down the list. So RAM is the first you might lose. So you should make it a priority. Who is the responsible person? Who is primary responsible for man managing coordination and execution of cyber security incident?

The system administrator on duty? No. The red team? No. Um the cyber security incident response team.

Yes, that's the answer. The CEO or the the CISO? No. So C is the correct answer because the cyber security incident response team are the primary people who are responsible for managing and coordinating the cyber incident response. The cyber security incident response.

They are the ones that will dish out the roles and responses to other team and they will be the one to stay on top of it. And within this team we have somebody called the incident commander. So but I will not dive into it. So I hope this um explains all you need regarding this topic. Stay tuned for more educative you know video on cyber security.

[Music]

---

## More in Incident Response

- Previous: [Phases of Incident Response - Part 2](2025-06-07-phases-of-incident-response-part-2.md)
