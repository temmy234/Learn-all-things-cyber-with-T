---
title: "Search Processing Language in Splunk"
date: 2025-09-10
video_id: 0dSLAVdUmV4
url: https://www.youtube.com/watch?v=0dSLAVdUmV4
series: "Splunk"
tags: []
---

[Home](../../) | [All Splunk videos](./)

# Search Processing Language in Splunk

**Series:** Splunk &nbsp; **Published:** 2025-09-10

[![Video thumbnail](https://img.youtube.com/vi/0dSLAVdUmV4/hqdefault.jpg)](https://www.youtube.com/watch?v=0dSLAVdUmV4)

[Watch on YouTube](https://www.youtube.com/watch?v=0dSLAVdUmV4)

## Description

In this video, we dive into Search Processing Language (SPL) — the powerful query language behind Splunk. SPL is used to search, filter, and analyze massive volumes of machine data, making it a critical skill for cybersecurity analysts, IT admins, and data engineers.  
  
🚀 What you’ll learn:  
Introduction to Splunk SPL  
Basic search commands and syntax  
Using pipes (|) to transform and refine results  
Common SPL commands like stats, table, eval, and where  
Real-world use cases for log analysis, security monitoring, and troubleshooting  
  
💡 Whether you’re preparing for a Splunk certification, just starting your SIEM journey, or looking to level up your data analytics skills, this tutorial will help you understand the fundamentals of SPL.  
  
👉 Don’t forget to like, share, and subscribe for more cybersecurity and Splunk tutorials!  
  
#Splunk #SPL #CyberSecurity #SIEM #LogAnalysis

## Transcript

Welcome back to another episode of cyber security and today we'll be learning about the Splunk processing language or should I say the search processing language. When we talk about the search processing language, I already created some slides here that we'll be using to just help us throughout this entire um series. So, Splunk or the search processing language rather is the search processing language used in Splunk that allows you to search, filter and analyze log data. So, think of it as a Google search for machine data. So, say for instance, for example, we all know what an SIM is and Splunk is an example of an SIM.

So, an SIM is a tool that aggregates and gathers log data into one particular place. So SPL is what we use to search through those logs to find data to look for data and to analyze data. So that's why I said think of it as a Google search for let me use logs this time instead of machine data. So it enables dashboards that is visualize your data also help you set alerts like very popular among sock analyst and those who want to learn sock. We talk about alert alerts.

Alerts. Alerts are should I say? Yes, basically just alerts when something happens within your organization and is suspicious based off of your rules is to trigger an alert. So we use SPL to create dashboards to create alerts and we use it to create advanced analytics. So the whole idea of or the structure of SPL is basically for you to search, refine, transform and visualize your data.

It helps to turn just normal data into insight that you can use to make informed decisions. So here are some basics of SPL that you need to know of. Here are some little basics of SPL. up. So first thing first and most important thing which we'll be treating is that queries flow in a pipeline using the pipe.

I'll explain what this means when we start doing a little bit of practical. So the most common commands that we have in SPL number one we have the search command. The search command is used to find relevant data. For example, you decide to search for event code 4625 which is the event code for field login attempts on your Windows operating system. Also, you can also use the fields command which can be used to select which particular fields to show.

I'll give you an overview of this when we are doing our practicals. Then also we have the stats which is used to summarize data. Maybe you want to count the number of login failures per user. You can do that with the stats command. And we also have the chime chart time chart command which is used to visualize trends over time.

Now say for instance you wanted to see at which particular time or what was the interval somebody was logging in. Maybe you wanted to see if the person logged in at what time the person logged in. You can use the time chart to actually visualize that. So the time chart helps you see the times different different times maybe see five five minutes trend and see the times that people actually logged in. So you can see 10:25 and so person actually logged in at this particular time.

10:30 and so person log at this particular time. So the time chart helps you to visualize that. So we'll go through a bit of that when we do the practicals. Now take note commands can be chained together for powerful analysis. So these commands a lot of times we don't just use them individually.

We combine commands together for actual more powerful analysis of our data. So for some examples of queries that we'll be dealing with is things like this. We would look at this later on. Then the flow of SPO like I said it flows in the pipeline is that it takes raw logs. It searches through those raw logs.

Then it filters those logs for whatever it is you might be looking for. Then you create a statistics and then you use it to create a chart. So SPL passes results step by step using the pipe which I'll show you. That is the symbol of the pipe. Each command is built on the previous output.

Think of it like an assembly line for your data. So say for example you were working in an automotive shop. In an auto is it automotive? Auto I think it's automotive. Now in an automotive shop what they do is that there's a car that has been assembled parts are assembled in a pipeline.

So once the first car drops on the first pipeline the let's say the engine is assembled there then it moves over to the next. Now the other pipeline where it's the other space where it's coming from gets feed up by another car. So whatever until this process has finished the other car cannot pass into the next phase. So that is basically what a pipeline is. So that is how logs are processed in Splunk.

So they are all logs then you search then you filter then you find out statistics and you find out the chart. So data is passed from the previous output. Let me say from left as yes from your left to right. Data is passed from the previous output onto the next output. So some of the key commands that we'll be dealing with today include the search command which is to find events like I explained earlier.

We also have the fields command which is used to select which fields display. We also have the table command which format your result into a table. We also have the stats command which summarizes your data so that you can see the statistics of that particular data and time charts also help you show trend over time. So some of the use cases in which we use SPL. Number one, we have security.

So you can use SPL to detect failed login attempts or brute force attacks. You can also use SPL to identify suspicious IP. For example, you could count login failures by the source IP address that they originating from. You can also track privilege escalation. For example, you can monitor events code 4627 which is for admin lo when somebody tries to login as an administrator.

Can use SP writing some SPL code to monitor that so that anytime that happens outside of work hours for instance you could set it such that it gives you an alert. So you can use SPL in sock now to spot lal movements where you can cross check for login across multiple host within a short period of time. Can also to investigate malware activities such as corate process creation and network connections. So it also help analysts move from raw logs yes that we get directly to thread for to thread detection and finally to incident response. So lastly, SPO let you ask structured questions of your logs.

Start broad that is start wide. Refine your results with pipes and filters. Use stats and time charts to extract insights and trends. So one last thing is that practice is key. Build queries, then dashboards, then alerts.

With SP you can turn raw machine data into actionable intelligence. Now let's get into the practicals for today. So this is our Splunk dashboard as we already know. And here we have our search and reporting bar which we use to carry out our searches. So just a quick little overview of what this is.

Now here is where you type in every single one of your commands. And here is where you reduce the time that you want to look for. So say for instance you wanted to look for um events that have happened within the last 24 hours. You can choose the time here within 1 minute window. You can choose it here.

All time real time today week to date. You can choose any time. You can even set the time yourself that you want to set your alerts or you want to set to see the particular events that have occurred within a particular time frame. You could use this to actually do that. So for this particular um logs I will be dealing with I'll be using the all time range.

So the first thing like you should know already is that data is stored in indexes. So indexes are just like containers. They're just like containers for your data to be stored. So yes, indexes are just like containers for your data to be stored. So when searching the first thing first that you need to know is that you need to bring up your index.

So like I said data is passed from left to right. So once I bring up my index index is equals to port v3 index is equals this is the particular um index I'm dealing with because this is the data I planned out for this class port v3. So like I said data is passed from left to right. So this is a particular data that is already inside here. So this data is everything we're going to be seeing here.

First off, take note. You can see how much it's counted. So we have 31,000. This at the end of the day counts over to 11 million logs. Now like I said, you can do what search.

So say I wanted to reduce this because this is too much. Imagine I was looking for um field login attempts attempts within this particular um what's it called again? within this particular um source or this particular logs or this particular index. I could not go individually scrolling through each and every one of them looking for login attempts. So what I can do here is okay, I will now filter down for event code 4625.

Event code 46625 is the events code that says f login what attempts. So as you can see here it passes the result of this data and then inside whatever is inside this data it searches this. So result of this data is passed here and says for example this could be saying something like inside B version 3 search for all events that have event code 4625. So once I click on this you'll see the number of events would actually reduce. So should reduce and we have just five events.

So imagine looking for just five events within over 2 million logs. That's like finding a needle in a h stack. So you can see the power of splunk here. It has reduced the number of events that we're dealing with. So here we now know we have what five field login what attempts.

Now so that's that about that. Now this is the pipe command in use here. So this first what we've done here is that we use the search command to find first this index all data in this index and then to find all um events code 465 that is few login attempts within this particular index. So this is the search command that use here. Then next we let's for example say I have um I wanted to count the um number of hosts that have this field login attempt.

Here's the start command and use start count by post. So once I click search here, so like I've explained earlier, I'll just explain this again. So what happens here is that this data that is here, this data that is here is passed over into this one. So what this means is that after looking for event code 4625, it now goes ahead to count all the event code 4625 by the host which they appear on. So these are all the host these are host on this particular system.

So it says how many of these host have a field login attempt and how many field login attempts do they have. So you can see here the first host here has one failed login attempt. The second host here has one field login attempt. The third host here has one failed login attempt and the fourth host here has two failed login attempts. So you can use this to count statistics and other things.

So say for example you had an issue and maybe you had over 2 million data and you wanted to find the particular um this thing um what's it called again the particular um let's say for example the particular host with the highest number of fail login attempts. Now there's a command called sert. Sorry, don't forget whenever you are moving out in next command make sure you use the pipe um command. So you have what we call sort. Now sort is basically like ar either you want to arrange in ascending order or descending order.

So by default naturally right now is arranged in what I call descend as is it descending order? Yeah, descending order. So what we can do right now is that when I say sort and I say minus count sort minus count and I click search. What this happens is that it now arranges it from the highest to the lowest. As you can see here you see the count the one with the highest number of field login attempts is put at the top.

So that's a very good example of using the stats command here. I hope you learned something with that. So the field command also is very very simple very very simple. So still dealing with our events code 4625 and I search again. So fields are just like um let's should I let's say spaces within this particular um events.

So if I open this event as you can see a number of fields over 10 fields here host source source type computer name blah blah blah blah blah. Now, some of these are however unnecessary. They're however unnecessary. So, when I'm looking for events code 465, what I would always look out for is things like which host this thing appear on and what is the name of the user that had a field login attempt. So using the fields command, so I could just type in fields and I could say host, account name.

So what this does is that it now reduces this number of fields that we have here to just the host and the account name on which this field login attempt had occurred. So once I click search as you can see here the fields first of all I've reduced. So instead of showing all those things was showing before it just shows me the host. So this is only the host. I think this should have yes this host and the account name on which that particular um field login attemper called.

So as you can see here you can see the host here is this particular guy and this particular guy and this is these two guys on this particular what host. So that's that about that. So one more thing before we call wrap this up. Now these are just basic commands. There's so much more.

I think I I will try to drop a link to the um docu what's it called again the documentation for SPL so that you can read through it and see more other commands that you can actually use in your sock environment. So say for example you wanted to monitor for events code 4625 on a particular account. So here we have this event code 46 and account name account_ore name sorry which account name which account name are we going to use now okay is equal to guest equal to sorry let me show okay yeah equal to guest it's equals to guest so you have this account name equal to guest now you You can save this as an alert such that whenever there's an event code 4625 on this account name guest an alert should come up immediately within your logs. So what I say save as alerts and I can type to it suspicious failed login attempt on guest account. Then I could decide to run it every week or run every hour or run every day.

It's just a search command. So if I click run every day at 00 a.m. and I say trigger alert when the number of results is greater than three such that if there are three failed login attempts if there are three failed login attempts within a short period of time on this particular account name guest it should give me an alert. So yeah I can add an action on what it should do. I could say add it to triggered alert or even possible send me a mail and then I can save it.

Okay, let me enable an action. Let me just add to triggered alert. So this is always more or less like a dashboard within your environment and you can see severity medium. So it's more or less like a dashboard within environment whereby you can visualize all your alerts and save it. So that means every single time there is an alert that alert will be displayed on something called your triggered alerts.

So where is triggered alerts? Triggered alerts. Triggered alerts. So every time there is a particular fail login attempt on this particular account, it will show up in your triggered alerts. I really hope you found this insightful and kindly like this video and subscribe if you love this and would enjoy to see more content like this.

Thank you. [Music]

---

## More in Splunk

- Next: [Splunk Explained: Components & Data Pipeline Made Simple](2025-09-24-splunk-explained-components-data-pipeline-made-simple.md)
