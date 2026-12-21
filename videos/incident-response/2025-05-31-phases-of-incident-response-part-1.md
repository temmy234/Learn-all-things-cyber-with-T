---
title: "Phases of Incident Response - Part 1"
date: 2025-05-31
video_id: a3GLd3erF5g
url: https://www.youtube.com/watch?v=a3GLd3erF5g
series: "Incident Response"
tags: []
---

[Home](../../) | [All Incident Response videos](./)

# Phases of Incident Response - Part 1

**Series:** Incident Response &nbsp; **Published:** 2025-05-31

[![Video thumbnail](https://img.youtube.com/vi/a3GLd3erF5g/hqdefault.jpg)](https://www.youtube.com/watch?v=a3GLd3erF5g)

[Watch on YouTube](https://www.youtube.com/watch?v=a3GLd3erF5g)

## Description

🚨 What do organizations do when a cyberattack hits? It all comes down to one thing: a solid Incident Response Plan.  
  
In this video, we walk you through the 6 essential phases of Incident Response and put a special spotlight on the Preparation stage — the most critical phase that determines how well you'll handle a real-world cyber threat.  
  
🔐 What You’ll Learn:  
✅ Why incident response is a must-have in every cybersecurity strategy  
✅ The 6 phases: Preparation, Identification, Containment, Eradication, Recovery, and Lessons Learned  
✅ Deep dive into the Preparation phase — what tools, policies, and training you need before a breach happens  
  
-----------------------------------------------------------------------------------------------------------------------  
  
📌 Phases Covered:  
  
Preparation – Building your cyber defenses, playbooks, and response team (💡 Most important phase!)  
  
Identification – Detecting and confirming a security incident  
  
Containment – Stopping the spread and minimizing damage  
  
Eradication – Removing the threat from systems  
  
Recovery – Restoring operations and verifying system integrity  
  
Lessons Learned – Analyzing the incident and improving your defenses  
  
------------------------------------------------------------------------------------------------------------------------  
  
🎯 Ideal for:  
  
SOC analysts & IT professionals  
  
Cybersecurity students  
  
Anyone building or improving a cyber defense strategy  
  
-------------------------------------------------------------------------------------------------------------------------  
  
✅ Like, comment, and subscribe for more cybersecurity training and threat response tips!  
  
#IncidentResponse #CyberSecurity #IRPreparation #BlueTeam #Infosec #PreparationPhase #CyberAttackResponse #SOC

## Transcript

Hi everyone. Welcome to another episode on Learn Out in Cyber with T. As we have wrapped up the topic on cryptography, I'll be moving into a topic called incident response. You know, I'll be looking into what incident actually means as opposed to event in cybersecurity. We'll be looking into what is incident response stages, what is even incident itself, and then incident response. How does it look like in cybersecurity? And then what are the stages that we go through when we are responding to an incident? I'll be picking just two out of the stages for this week.

And then for next week or couple of weeks, we'll dive into the remaining part of it. So stay tuned. So as I mentioned, that I will be looking into what is the difference between security event and security incident. So basically, security event is just an observable occurrence in a system or in a network. It is harmless. An example could be a user login. It could be a firewall update. But for security incidents, it's actually when you detect like a security breach or like a security threat, it is harmful actually.

So it could be something like malware detected and all of those. Now why incident response? Incident response is a structured process by which we detect, respond, recover and learn some lessons from an incident, from a security incident. This is the structured process that we put in place that helps us to detect, to monitor and to recover from some of these security incidents. So basically, there are different stages of incident response. And I'll be briefly talking about these stages. And after talking about these stages, we'll dive deeper into two parts of these stages just to help you understand properly.

So we have about six stages of incident response. We have preparation. We have identification. We have containment, eradication. We have recovery and lesson learned or post incident lessons or something like that. Some people call it post incident lesson learned or they just call it lesson learned. So I'll be going into brief details about each of these stages. And afterwards, we'll be diving into two parts of the stages, which is preparation and identification. Now for preparation, what happens with preparation? Preparation is when you're getting ready that an incident might occur.

In this stage, the incident has not occurred yet. You're just getting ready that an incident might happen. And this is the stage where you set up the tools, you set up the processes. You train the team, the team that is supposed to respond to the incident. You train them. It is in this stage that you create something called incident response plan and playbooks. So in this plan, you get to define the roles and responsibility. In the playbook, you get to define what happens when. If it is a yes, then it goes to this thing.

If it is a no, then you close the ticket. You know, that kind of thing. That's all we call playbook. Now, in this preparation stage is when you get to define all of those. And also, it is in this stage that you train your staff on fishing, simulated fishing. Not the real fish, but simulated fishing that could occur in the organization. It is in this stage that you also teach your employees about password hygiene. What does it mean to have a strong password? You know, have that you shouldn't use your first name 123 or use your organization name 123 to create a password.

And it's also in this state that you get to set up your login and monitoring tools, like your SEM tools, where you get to install your antivirus, you know, to monitor and be sure that everything is in sync. It is in the preparation state. Now, in the stage of identification, what does identification mean? And identification just means that you detect and then you confirm that it's really a security incident. Now, sometimes you detect and eventually find out it's a false positive, then you close it again. But in the case where you detect and confirm that it's actually a security incident, this is where identification comes in.

Where you're monitoring the system and the network, you're analyzing the logs and you are deciding if it's really an incident. And in this case, maybe the same to actually detect that there is an attempt to login into your server from a foreign country, a country where none of your employees reside. You know, they analyze the log, try to look into it and identify whether it is actually a security incident. If it's not a security incident, it could mean that maybe one of your employees actually travel to a new location and decide to login into your system from that new location that none of your employees actually reside.

And then the ticket will be closed. But where it is determined that nobody is in that location, then they will start to analyze the log. What is the person trying to do? Is the person already in the system? Can we declare and press the button that we actually have a serious security incident? Now, for the part of containment, containment is stopping the attack from spreading. So let's say, for example, you've already seen that there's an attacker in the system. Maybe they've attacked maybe one endpoint or two endpoints.

You know, imagine that I've explained at the beginning of the channel what endpoints mean. It could be your phone, your mobile device, it could be your tab, it could be your laptop, and all of those examples. So let's say it has actually gotten into one of the endpoints, say the laptop, all of that particular employee, for example, if it's really a security incident, then containment is stopping it from spreading. Spreading it to other employees, you know, containment is isolating it, you know, disabling the account, blocking malicious IP.

If it has to do with IP, you know, blocking the IP to be sure that it's not going to spread around to other endpoints or other system in the organization. Now, eradication is removing the root cause. An example of eradication could mean that you are patching a vulnerability. Maybe there is a vulnerability associated with a server or with a system in the organization, and an attacker is able to penetrate into those systems because of the vulnerability. Now, eradication would mean that you're patching that vulnerability. You know, you are deleting the malicious file.

Let's say there is a file that has been dumped in your system. You're deleting it. This is the stage of eradication. Now, recovery. Recovery means that you're bringing the system back safely online. You're bringing up the system back safely. If, for example, it's a user credential that has been, you know, that's actually gotten into the hand of an attacker, an attacker is using that credential to get into the system or move around the system. Now, bringing it back safely, let's say you have isolated it. You know, by the time you are trying to contain it, you are eradicating the root cause.

Now, recovery will mean that bringing that user account back online, back active, but safely. And it's also in recovery that you get to monitor so that there is no reinfection. You know, you reconnect to the endpoint or the system to the network. You monitor for sign of reinfection. It happens in recovery and the system will be ready for normal operation. And then for lesson learned, like I previously mentioned, lesson learned is reviewing what has happened so that you can improve for next time. You know, you hold meetings among the teams that have responded to these incidents, you know, ways to improve.

You even update your incident response plan or playbook. You can update it from lesson learned. Now, if I would explain this in simple terms, preparation will mean that you're locking your doors, you're installing cameras, you're teaching your family how to be safe online. Identification could mean that you hear that, you know, the alarm went off in the house or you see a broken window. Now, containment will be locking all other doors that does not have this broken window and calling the police. Now, eradication would mean that you remove the burglar, you fix the broken window.

Recovery would mean that you clean up the house and you live in your house, receive the incident never or call. You live peacefully back in your house. And lesson learned would mean that you could install better locks and upgrade your alarm system. I hope this explains it. So, we'll be diving deeper into preparation and identification for this week.

So, because of time constraints, we will not be looking into the identification stage. So, we'll just be talking about the preparation stage of incident response, like I mentioned. Now, you know, initially, I told you that the preparation is the stage where the incident had not happened. So, this is the part where you get the people ready, the processes, the technology in place to be able to respond quickly and effectively if an incident happens. So, this is like building emergency response in case a fire breaks out. You know, sometimes fire doesn't break out, but you are sure that when they hear the alarm at the fire station, they know that the fire is happening somewhere.

They are ready, they are prepared. The team is geared up in order to move into action. Now, I'll be explaining key components when it comes to preparation stage. Now, the first thing I'll talk about is the incident response plan. I initially mentioned it. So, this is like a formal document that is being prepared. In this document, they would analyze what an incident is. And in the beginning, you know, I specifically mentioned that there is a security event, there is a security incident. An event is just an occurrence.

An less occurrence. An incident is when there is a security breach or a threat. So, now in this document called incident response plan, there is something called, you know, what incident is. What actually translates to incident for, you know, that company or that organization or that bank or whatever it is. It is defined with responsible. It's also defined in this kind of document. Remember, we're talking about incident response plan, the document itself, it's a document. We is responsible at different stages. Who does what? At the identification stage, who is working on it.

You know, which team are coming together to, you know, identify or detect the, you know, the incidents or whatever has occurred. The roles and responsibilities are stated. And also, what step to take during the security incident. What are the steps you need to take? What are the contacts? You know, also the legal step, because when there is a security incident, you also need to work together with your legal team. You need to work together sometimes with your media in order to, with your PR, rather, I think, in order to know what to tell the media about the incident.

Because when an incident happened, you can't just go about, you know, when you're asked by somebody on the road, even a colleague sometime, they try to confine the information as much as possible. You can't just say, oh, we have a security incident somewhere. You need to make sure the communication is through, you know, the right channel or the communication to the public about the security incident because sometimes when a security incident happened, they want you to communicate to the public. They want you to communicate to the vendors or your clients to be able to tell them.

So in this case, you have to state what step to take, when to involve the PR team or whatever it is. So say, for example, in a bank document, there is a 10-step that needs to happen if they have a ransomware situation, like who calls legal, who undoes backup. Our customers informed. Say, for example, a bank actually have ransomware issue or maybe, you know, an attack that expetuates some of the customer data. How do you communicate with the customer? All of these details stay in the incident response plan.

Now, after the incident response plan, like I said, the roles and responsibilities are defined. You know, who leads the incident response team? Who would communicate with the stakeholder? Now in an organization, you have people who are in the sea level, you know, with the media, you know, public. Who communicates with them? Who communicates with the stakeholder? Who collects the evidence? There are different roles when it comes to incident response. We have the incident responders, you know, the SOC team. We have the forensic analyst sometimes, you know, analyzing the evidence.

We have the network admin who is looking into what is happening in the network. We have the incident commander who is commanding the other team. We have the legal team. We have the public relations team that work together. And this is the roles and responsibilities that have been defined in the preparation stage. Don't forget, we are still in the preparation stage. Now, there's also a communication plan in this preparation stage. We have communication plan where we notify the management. Sometimes we have to notify the regulators. Let's say, for example, you have a bridge that is related to GDPR.

You have to inform the regulators around GDPR to let them know that, you know, customer data or employee data has been extirated. Sometimes you need to inform the customer. So you have to plan the communication around this, which also happened in the preparation stage. So there's always a communication template, the one that goes outside or the one that stays inside. It has to be in place in the preparation stage. Also, training and awareness happens in preparation stage, like I mentioned previously. So this is the stage where you teach employees how to report fishing, how to report malicious activity, how to report even insider threats when they see it.

Not to think that, oh, this person is my colleague. Maybe they don't mean any harm. You should report. There should be a place in the organization where you can report if you see something malicious or if you see something suspicious, if you see somebody copying company's data and they are behaving strange. You should also train employees to understand that, you know, cyber security matter. And this is the stage. It is in the preparation stage that you actually teach them all of this. You call, you do like simulated fishing sometimes by monthly, sometimes once in three months per quarter in the organization just to test that the employees are actually ready, you know, in case an incident occurred.

And it's also in this case, in this stage that you conduct the tabletop exercise. So training your employee in the preparation stage entails all of that. Also, it is in this preparation stage that you also set up, you know, tools like EDR, EDR is endpoint detection and response that is being, you know, put on every endpoint in order to detect if there is any malicious activity. SEM2. SEM is security incident and event management. So SEM2 is like a tool that takes data from, maybe the firewalls, another place to CDR, pull them together in a central place where you can see the information together.

Maybe you can set an alert. So alert you if there is something that is out of the baseline that you have defined. You know, it is also at this point that you set up a firewall to have a centralized login. You know, you set up the tool that will detect if an incident is happening. An example of a SEM2 will be Splunk. For those who are familiar with Splunk, endpoint detection will be, you know, Sentinel-1. Sometimes you have also backup solution in this situation. Now, there's also a part in the preparation that has to do with policies and procedure.

Now, there's always a rule for what happens with password security, what happens with patch management, remote access, data classification, and handling. It also has to happen in preparation, not after the incident occurs. Don't forget, preparation state is before the incident. So there's also a part of third party readiness. Now, you need to also review in this preparation state what the vendor's contract entails. Do they even have incident response procedure too in their own company, just in case? Let's say you have your third parties handling your data somehow.

So if an incident happened and, you know, somebody extracts your own company data from their own system, do they have incident response procedure? You need to review this in their contract to be sure that they're also ready in case of an incident. Now, your legal and compliance also have to be prepared in the case of security incident. They need to know the legal obligations. What does GDPR say about, you know, employees data, customer data, vendor data? If there's a bridge, what are the notification steps? How do we notify the regulators?

How do we tell them? For some law, for something like GDPR, you need to notify the regulators within 72 hours. And for the new one that we have, this needs to, you actually need to notify them within 24 hours of detection of security incident. All of these goes into the preparation part of security incident. So basically, the preparation is a lot. And that's why I took my time to explain each of them so that you can know what until. Sometimes the question might come that they'll mention something and say, okay, at what stage of incident response do we have, you know, the tabletop exercises?

You know, that it's the preparation stage. Or at what stage of, you know, and the incident response, do we set up things like SEM tools, like antivirus, like EDR tools? It's also the preparation stage before the incident occur. I hope this has been helpful. Thank you. See you next time.

---

## More in Incident Response

- Next: [Phases of Incident Response - Part 2](2025-06-07-phases-of-incident-response-part-2.md)
