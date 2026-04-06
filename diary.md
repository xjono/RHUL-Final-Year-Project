# Final Year Project Diary
## Playing Games and Solving Puzzles with AI
### Jonathan Martin


---
06/04/2026

Today I am merging in the last gui-changes I made over the previous week. The project is in a stable and working state to record my project demo video. This new week marks the start of my code freeze. The changes involved adding small visual elements for the GUI to finish the last coding changes mentioned in my previous log. I am at the last stages of my report, revisiting sections and making sure it is of good quality to submit soon. I have enjoyed this module a lot and logging the process really has shown the progress made throughout my academic year :) 

---
31/03/2026

Having worked on testing the scaled version of sudoku on my test rig I knew it was going to be straightforward to implement in the GUI. It took a couple of tries with fixing and adjusting the GUI and functions but overall this feature is now complete. The 16x16 puzzle is now usable in the GUI and the user can generate puzzles and try solve them with my solvers. A concern is as the puzzle has a much larger domain my solvers will take a considerably more time to solve it. This will be a comment I will need to make in my project video and I will simply demo an "easier" instance to prove its functionality. I am slowly working my way through the last small coding changes needed and have been prioritising my report work.


---
30/03/2026

After a long weekend, I have successfully pushed my analysis script and finished generating the plots for my results. It was initially very challenging to get started with the data visualization, as I was not too familiar with matplotlib and seaborn. However, I now fully understand why these packages are the industry standard for presenting data with professional, high-resolution graphs. Using pandas alongside them really helped me grasp the concepts of data manipulation and made this possible.

This weekend was quite stressful having crunched my data analysis towards the end of my project but was also influenced by an unprecedented hardware failure. Embarassingly enough, my laptop charger failed unexpectedly. I quickly mitigated this by ordering a replacement, and during the downtime, I used a friend's and campus computers to follow tutorials and read documentation on how to properly code and graph my data so I wouldn't loose momentum.

I am now approaching the start of the code freeze next week, so I am slowing down on adding any large features to the GUI. I have a few small usability tweaks left to make, and then my focus will shift to reviewing my code and writing/refining my final reports.


---
26/03/2026

Today I had my final official supervisor meeting. All the final deliverables were addressed, and I have planned out the exact actions needed to finish them. This week will consist of executing those actions and analysing the data I am collecting for my report. I will be focusing on comparing my solvers both theoretically and practically with my test rig, ensuring I highlight their specific pros and cons. I am also planning to use my 5 day extension to add an extra week to my coding development phase. After that, continue with the code freeze as planned to focus writing the report. Finally, support for dynamic sudoku sizes has been added, allowing me to experiment with 4x4 or 16x16 puzzles to observe how my solvers handle scaled puzzles.


---
23/03/2026

This week marks the last week before my coding freeze. The test-rig is still in development. My supervisor approved the testing strategy and provided some feedback via email. My priority is to keep working on my test rig and address these comments to then show my results during Thursday's final meeting. The deadline is getting closer and I am aiming to continue with a constant steady workflow as now I have also almost finished my other coursework projects.


---
19/03/2026

Since my last diary log I have continued with looking at testing my solvers and have sent a draft of my strategy to my supervisor as mentioned earlier. The test-rig script has been generating good data on my initial benchmark tests and I will look into how to appropriately graph/explain the information gathered in my report. I am also starting on my Professional Issues report and following the guidelines/advice given on the moodle page.    


---
16/03/2026

Sprint 4 has come to an end and Sprint 5 has started. It is my longest sprint being three weeks instead of two as it is my last push to fully finish my FYP. I am at a good state with testing and will send a draft to my supervisor for him to see my progress. I will also be dedicating much more time to my report these last coming weeks. In this sprint the target is to finish any work from previous sprints, look into improving the GUI and possibly look at variations of sudoku to test. 

The dataset I am using was made in the aim to train Neural Networks and had a huge amount of easy puzzles for it to learn. In my case though that amount is not required and I can easily spot a pattern/gather useful data from a much smaller portion. I have trimmed the data down and began using it to compare my solvers, so far as they are easy all solvers find a final solution but this is still useful as it gives me an idea of how many target_clues AC3 needs or how long each take when solving "easy" puzzles. 


---
13/03/2026

After a busy week, I have made an update addressing the biased puzzle generator. I'm keeping it because it addresses my final deliverable of generating unique-solution puzzles and can still be used when comparing solvers, looking at how they all approach a puzzle and reach the same solution. Moving forward, my testing strategy will compare my solvers performance accross these type of puzzles: (generated unique, generated random, external dataset and larger grids). 

Each will play a role in determining the solvers pros and cons and how they all compare in terms of coverage, time taken and memory used. I have been dedicating more time to my report this week and will soon be making the skeleton for my data collection chapter. I plan to ask my supervisor in the next week for some feedback on a snippet of my testing as a proof of concept and see if there are any changes needed or comments to address my testing strategy.


---
09/03/2026

I am half way through the current sprint 4 and can confidently say I am following my Term 2 timeline quite well. All major work on my solvers is complete but I will keep an eye if any small adjustments or doc-strings are missing to maintain my code. 

This week I will carry on working on my sudoku puzzle generator and my projects test rig. An issue though with my current puzzle generator is it is biased to my backtracking solver and I will need to fix this to ensure fair and correct testing. I will need to try find a more appropriate logic to generating puzzles. 

Testing each solver and recording the data is vital to my project and I want to make sure I analyse this well in my report. I have given some thought to this already and I'm thinking of looking into the time and memory used of each solver. 


---
06/03/2026

Today's catchup meeting was really useful and answered most if not all of my questions. In preperation for the meeting I had made some questions and now have made notes on how to work on them in my mini physical project diary. My supervisor gave me comments or hints in the meeting that I will go over and remember when going forward with my project work. I also asked when our final meeting would be (roughly the 20th of March).

An important topic we covered today was the Acyclic Constraint Graph (CG) solver and cutset conditioning. The idea is to assign values to a specific subset of variables to break all the cycles in a CSP, allowing the solver to sweep through and finish the puzzle in a single pass without backtracking. While this was interesting to research, we concluded that it's highly impractical for Sudoku. This is because Sudoku cells are so deeply interconnected through overlapping row, column, and grid rules, that the constraint graph is completely full with cycles. An idea was to look into python packages like NetworkX to create the constraint graph but would still prove too difficult to solve the issue.


---
04/03/2026

In my previous diary log I mentioned I was going to work on my Acyclic CG solver which was a slight inaccuracy as in the previous supervisor meeting my supervisor and I talked about the features I would implement and what order roughly. The research on Acyclic CG is still useful and very relevant but what was originally planned was to cover the Z3 code from an AI module in the university. It would represent exploring "commercial code", and how it compares to my current solvers. 

I have already started working on researching it and debating on whether to use the .z3 file or look into taking inspiration from it and implementing it into my project using the python package z3, in particular the Solver() class given. 

This Friday I have organised a quick catchup meeting to discuss this and my report with my supervisor.


---
02/03/2026

It is the start of a new Sprint and I will be following the project plan as follows:

- I will still be extending last weeks work on my Z3 Solver (going to pause work on Acyclic CG) solver

- I got ahead of myself and looked into puzzle generators and have now got a working concept which gives me more time to work on my last remaining solver

- Now that the generator is working I will also be thinking of how to create a test rig for my project (and if to use my generator for it or a pre-made dataset)


---
24/02/2026

To recap last week I worked on refactoring my first solver. The original backtracking implementation was functional and worked as a proof of concept but lacked the abstraction necessary to be used in comparison with my other CSP solving techniques. However, I noticed how the backtracking performance suddenly dropped in performance because of Sudokus large domain of values and so have opted to use a heuristic like Minimum Remaining Value. 

A simple sidebar has been added to the GUI to track metrics and data I will be looking at for my project; so far the time taken and cells completed when a solver is run. I also experimented looking at using Map Colouring as additional tests confirming the solvers capability.

I am going to make sure to write this in my report this week and try carry on working on this sprints target and some features covered in my supervisor meeting last week.


---
19/02/2026

In the previous log I fogot to mention some other topics dicussed in the supervisor meeting:

- A goal is to use "commercial code" to compare to my solvers to see how they compare in terms of efficieny. The code is written in a z3 format and my supervisor suggested it would be an interesting area to cover. 

- The extension mentioned in the last log was to look into scanning a sudoku board using machine learning, taking a picture of a paper sudoku puzzle and bring it in my application. Taking Deep Learning aligns with this well as we are learning about the EMNIST dataset (set of handwritten characters) and would help me a lot with recognising numbers in a hand drawn sudoku puzzle.

- When testing my solvers I will need to research further what is the best strategy (if to compare how solvers solve X amount of puzzles, or larger sudoku puzzles eg 15x15 etc..) 


---
17/02/2026

This week marks the beginning of Sprint 3, with the primary goal of investigating a new solver for my FYP. I am going to extend Mondays spike session to look further into planning my requirements as my supervisor meeting today helped lots with clearing things up. I am slowly grasping the concept of Acyclic CG and how it looks at solving CSPs. 

I am thinking of setting weekly targets for my report and slowly divide the targets into reasonable sub-targets to work on in the weeks to keep myself accountable and maintain a good flow when working on my report.

Adaptations of sudoku are a future objective to pursue for my project and would be key in further testing my solvers. I have been thinking about another extension which I am not yet sure if to work on but would be of great value to my FYP so I will mention this in my supervisor meeting and how my progress could deduce if it will fit in my projects timeline.  


---
12/02/2026

I have been experimenting a bit with my GUI and have chosen to use a ComboBox to display the solvers I have available to the user. Alongside this I have divided my GUI into two panels, the left for the sudoku puzzle and buttons and the right to house the data/metrics gathered from the solvers to keep a clean layout. So far it is quite basic but a good proof of concept to begin with and discuss with my supervisor.  

I sent another email to my supervisor and we have scheduled a meeting next Wednesday at 9:30-10:00 am. I have made notes and will cover future features I am thinking of implementing in my FYP, how they would allign with my timeline and their feasability. My report hasn't changed much and I will need to get on top of it, not to fall behind.


---
10/02/2026

This week I will make sure my AC-3 solver is well tested and documented in my codebase. I will follow up on my supervisor with the email sent previously and in the meantime look at ideas for my GUI and how to present the different solvers available for the user. An initial thought is using a drop down box to display the possible solvers. I have progressed quite a good amount in terms of my code and now should also address my report to make sure I am on track for the final delivery of my FYP.


---
07/02/2026

Successfully implemented the AC-3 (Arc Consistency Algorithm #3) solver and it is now integrated with the GUI! This solver allows the system to logically prune the Sudoku search spaces using the values and rules defined. The Standardized CSP Foundation architecture supports for any future CSP solvers with (hopefully) zero changes to the core structure. I implemented the neighbours mapping using a dictionary of Python sets. This was a deliberate choice to ensure $O(1)$ lookup times when checking constraints and to prevent duplicate arcs from bloating the AC-3 queue. I got stuck many times and had a critical bug where the neighbour generation loop was returning prematurely, which initially resulted in an incomplete constraint network and caused issues when debugging but felt really good to spot.


---
04/02/2026

Today I made good progress, specifically finishing my CSP_foundation class. This architecture allows any CSP to be introduced to my codebase and ensures compatability with any implemented CSP solver. I am awaiting a response to an email I sent my supervisor Monday regarding project changes/ideas. His feedback could determine if I will need to make some changes for my final submission. I have also been working on implementing the AC3 algorithm, which is the primary goal of this sprint. I have been consulting multiple resources to grasp the concept fully, including some detailed Stanford online lectures (which I need to cite). Having worked more on this has revealed more considerations I need to make, some examples being:

- How will the user select which solver to use ?
- How will I document the "stats" (performance metrics) of each solver ?


---
02/02/2026

This week marks the start of Sprint 2. The key goal for this sprint is to introduce a ac3 (Arc Consistency Algorithm #3) solver. It is a well known strategy to solve CSPs operating on the constraints, variables and the variables domains. The status of the CSP during the algorithm can be viewed as a directied graph, where the nodes are the variables of the problem, with edges or arcs between variables to represent a constraint between them. The algorithm's goal is to ensure that every arc is "consistent". 

I will be starting this sprint with a spike session to further familiarise myself with this concept and how to introduce it correctly in my project. It will involve looking at how to further structure my sudoku puzzle into a CSP for the algorithm to work smoothly. This is going to be the foundation for other solvers I will be introducing and is of great importance to my project. 


---
28/01/2026

At the end of last week I sent an email and confirmed with my supervisor to meet at 10:00 AM today. The meeting was really useful as we discussed the interim feedback in depth and the future steps for my FYP. 

It's main focus highlighted the areas to improve and to maintain a consistent workflow to ensure I can succsesfully finish implementing all the key features of my project. I was given advice on how to visualize some CSP solvers using a website called editor.net and will definetly take time to explore this and document in my report. 

My term 2 project plan marks this week as my last refactoring week so I will make sure that everything is in a good state to move onto introducing my new solvers.  


---
24/01/2026

I have been working on my report, mainly touching on comments from my feedback and slowly addressing each one. I will be researching more as my theory is very light and I should expand on it to further explain my FYP. I also need to work on my bibliography as I will need to add a literature review covering why I am including each entry and make sure I cited each appropriately in my report.


---
22/01/2026

This is the first diary log for Term 2. I successfully completed the checklist from my previous log for the interim submission, though I recognize there is still room for improvement in my README. Having recieved feedback on my interim submission yesterday, I will be working on it straight away. I will send an email to my supervisor to schedule a meeting to discuss this and to address my term 2 timeline. I feel confident moving forward and will make sure to fully address all the feedback to improve the quality of my final year project. I will also be following this weeks term 2 timeline agenda which is to address any term 1 tech debt and start further brainstorming my solver ideas.


---
09/12/2025

This last weeks (11) plan is to go full throttle on my Interim Submission. A quick recap and checklist for the week is:

- Need to make sure my main branch is up to date 
- Review my projects readme (for deployement and instructions) 
- I will be using OBS to make a video to display my project and follow the marking grid. 
- I submitted my presentation last Thursday and will be presenting tomorrow! 
- Finish up my Report and Retrospective docs

---
02/12/2025

Starting week 10 marks the freeze to all development to code. This is to avoid introducing any half working solutions and ensure that the current state of the project is working correctly. In the end I have decided to leave the pipeline and will disable it later this week to integrate it next term. Its use case looks very useful and will need to put more research/time into it to work well. I will spend this week working on my report and deliverables for the final year project. I will also be developing my slides to submit this Friday and make sure to rehearse them well.  


---
29/11/2025

Today I managed to sync the backend with the gui. It was quite tough especially having a really silly mistake in my sudoku_board logic which took ages to find out but I have finally synced them and feel confident the code is in a good stage to write about in my presentation and video demo. There is one more thing I would like to try do tomorrow and this is to try fix my pipeline. I have left it for quite a while and I am missing out on the potential it can offer. I am thinking of using it for code coverage, running my tests to see if they all pass and cover all cases. Pre-commit checks were an idea and need to see more about that, possibly looking into them over christmas and for next term. Currently I am just making sure I am sticking to a fixed standard and checking my tests with python -m pytest in my product directory.


---
28/11/2025

This week has been a bit intense with coursework and modules but I am almost finished with the development of my FYP before the code freeze next week. My last task is to sync my sudoku board and solver logic with my gui to show them visually in action. I will also be focusing on my report to make sure it is in good shape for the interim deadline. I have emailed my supervisor to see if he would be able to give me feedback and we are going to meet monday next week to discuss this. I have been working on a UML diagram to illustrate my project and slowly working on my README to give instructions on how to run my project. I have in fact printed it out and want to go through it with my supervisor to address any issues/missed points. My thought for printing it physically is so it will be easy to spot any steps that are more complex and make notes to fix them!


---
23/11/2025

Week 8 is ending and the Interim Report deadline is approaching. Following this week's plan to further explore my project, I have planned out the code structure for my FYP and the last proof of concept. Since this final proof of concept significantly ties in my FYP, I will ensure it is up to standard so that it can be used for my Final Report as well. I am going to split my project code into the Sudoku Puzzle core logic, its GUI and the solvers I will be comparing. Using this approach I plan to then make sure I can easily track their performance to compare and document. My aim with the puzzles is to have a variety of options to use, either having a large static quantity to use or possibly extending this to generate my own puzzles. When assessing the solvers effectiveness, keeping track of statistics such as time taken, mistakes made, etc.. is important.


---
19/11/2025

Today I attended the Final Year Project lecture which covered what our FYP presentations would be about. They are 10 minutes long with 8 minutes presenting and 2 minutes to answering any questions asked. I'm looking forward as I like presenting and want to improve in it, making sure I am clear in what I am explaining and cover the necessary content without overdoing the slides. This reminds me about the overall interim deadline which I will be taking very seriously. I plan on looking at the marking grid for it and make a checklist. I will aim to tick all the boxes in order to make sure I am covering all the content necessary for a good report. 


---
17/11/2025

I noticed that in a previous diary log (10/11) I mentioned and covered contents for this weeks Project Plan topic. Last friday I mentioned some of those extensions but I will need to prioritise important features and the key concepts. Thankfully this only means I am slightly ahead of schedule but I still need to push the last proof of concept. Unfortunately this period is quite busy with deadlines for my other modules and plan to spend more time on my FYP in the second half of this week.   


---
14/11/2025

Today I will be focusing on working on the last proof of concept which is solving a simple example of my final year project puzzle. I may be getting ahead of myself with researching the puzzle and its variations as this is a future goal I have in mind but this is definitely valuable for this proof of concept. The way I want to make a simple version of sudoku is by either having a puzzle with very few missing cells (straight forward) or shrink the grid to reduce the range of numbers. This logic may not directly suggest that the puzzle is "simpler" if talking about the difficulty but could mean it is less computationally intense for a solver. It can also be reversed and it has been interesting to come across these other variations, some being proportionally bigger and some also showcasing that the grid does not need to consist of perfect squares. 

With the amount of puzzle variations there are I will need to plan which can be suitable and how to display those on my gui. I also need to take into consideration a very important factor with any of these puzzles and it is how to deal with their solution. In the near future I want to further develop the gui I have as I want to add a feature that: 
- Allows the user to input their puzzle 
- Or display a random puzzle from a static library 
- Or randomly generate them

In all these cases the end state can be that there is no solution, or there is a single solution or there are multiple solutions (could have a pop-up or message to display these states). There are many ways a puzzle can lead to having multiple solutions. One I learned about is called a "Deadly pattern" which states that there can be a state with an interchangeable pattern. This can lead to having multiple slight variations, all leading to a valid solution. 


---
11/11/2025

The Sudoku GUI has been successfully improved. I still have some changes in mind such as some minor styling, adding a clear board button and generate board button. The GUI is an important component to my project as it will be the first visual component and display the various solvers I will code. Being in the first stage of my project I want to ensure that the board has all the main fundamentals and is functional. Minor adjustments are to be expected throughout the timeline. 


---
10/11/2025

This week following my project plan I will be further exploring my FYP concept. So far the early deliverables have been very helpful with brainstorming how to execute my FYP and are covering relevant important topics. I do have some backlog to deal with from week 6 because of unexpected events and important deadlines for other modules so will address those in this weeks logs. 

---
06/11/2025

Just pushed my initial attempt at making a simple GUI for my Sudoku solver! It doesn't feel like much, but it's definitely a start. This week has been quite busy with other modules and recently I've been using my physical diary much more to take down small notes of ideas and plans I have for my FYP. Some pages cover the simple gui proof of concept and how to tackle it. 

I will be making sure to document my choices in my report, including my conclusion to use PySide6 to develop my Sudoku application. I am making sure to list its pros and cons and aim to slowly learn about it, as it is a very powerful library (being a python binding of the C++ based Qt framework). This proof of concept will also link to the literature review as I am looking into the Model Control View (MVC) design pattern, which may be optimal in my use case. This is going to be important as it will be the base for my Sudoku solver view and I definitely want this to be universal and work with all my "solvers". 

I am aiming to stay on track with my project plan and will most likely use the rest of this week to focus on looking into CSP and the other proof of concepts 

---
30/10/2025

This week has been productive for the literature review. I've been researching about most of the early deliverables and documenting design patterns for AI and search, backtracking, and recursion. These topics have been straightforward because of some initial research I did on them to begin with during my FYP planning, and I'm ensuring they are tied in well with it. My aim is to carry on working on the reports this week and follow my timeline, this week being draft my FYP report and carrying on from the previous week to try tie any useful research back to my FYP.

---
28/10/2025

Yesterday I was late to my second supervisor meeting but was lucky that he did not have any meetings later so we managed to still talk about my project plan feedback and overall thoughts on my final year project. We talked about my timeline how it has good weekly granularity for early deliverables and how I should make sure to follow it well to ensure a smooth working flow. We highlighted the importance of the reports and meeting the criteria with each early deliverable as they would be crucial to my interim report and how they are designed to help with my final year project. We talked about some AI strategies for sudoku and talked about the defenition of these strategies, how they are applicable to many solutions by just changing the rules and environment. We mentioned a couple being backtracking and recursion with heuristics, CSP, A* search etc. 

---
23/10/25

Earlier this week we recieved the project plan feedback and I will make notes on areas to improve for my next supervisor meeting set next monday the 27/10. Overall I agree with the feedback, some specifics being I need to look at more resources and defenitely should not delay on starting the literature review (Reports) as this will help a great amount in working on my FYP topic. I will mainly aim this week to work on some of the reports as they will directly help with brainstorming my FYP and keep me on track with my Project Plan timeline. 

---
19/10/25

Completed my first solution to the 8 queens problem today! I realized my initial iterative approach introduced complexity and complications, which then allowed me to try out a solution using recursion that worked out in my favor. The process also helped me work through the details of my solution: 
- Simplifying my is_safe() function by removing the unnecessary checks for queens
- Fixing my backtracking step, which was initially faulty due to incorrect logic 
- The occasional confusion with my column and row indices

This has also led me to think how there are ways to improve this solution, which I will mention to my supervisor. Some examples being: printing out all the solutions, changing the size of the board, making it look more human readable etc.. 

---
18/10/25

I had initially hoped to make another commit earlier this week to work more on the 8 queens problem. However, I had two summative quizzes on Friday taking most of my time. I will dedicate time to the problem this weekend instead. I feel I have a strong understanding of the problem and solution, I simply need to focus on its implementation.

---
15/10/25

Today I am planning on tackling one of the proof of concept coding tasks for my Final Year Project, "solving the 8 queens problem". I play chess as a hobby and have heard of the puzzle already so I know the fundamentals. I have also studied backtracking before so I will need to learn how to apply my knowledge in terms of code. I plan to try set a Supervisor meeting for early next week to quickly discuss about my Project Plan Feedback and some small queries on the Early Deliverables. 

---
07/10/25

This week I will be mainly focusing on working on my Project Plan, which is due the 10/10. I am also familiarising myself with GitLab and Git again and aiming to keep my branch and commit names clear and concise. In addition, I'm continuing to narrow down the main game/puzzle ideas for my FYP while doing some research on the "Early Deliverables" to stay on track. 

---
03/10/25 

Today I had my first meeting with my supervisor, and was very useful. We mainly discussed about my FYP description covering its aim, background and some of the listed examples with a highlight on the "Early Deliverables". The discussion gave me a clearer sense of where to start and how to approach my Project Plan as well. Right now, I only have vague ideas on what puzzle or game I want to use, so I will need to brainstorm and decide which one to pursue for my FYP.