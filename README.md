Final Project
Madison Hoover 
Programming For Lawyers 
December 7, 2026 

Purpose of the Program:
The code for my final project checks case citations in the provided legal memo against the full text of these cases cited. The program reads a memo and the case files being used to support the claim, and compares the cited information to the source. Then the code produces a citation review file. For each citation, the review prints whether the citation is accurate and whether the case supports the rule cited in the memo. After the code has run, it classifies each citation as Accurate, Partially Accurate, or Inaccurate and explains how the user could correct any errors. The program would be useful for the editing process. 

How it was Built: 
My final project code adapts the agent3.py code provided in class. My code has list_files and read_files, and sends the prompt to the gpt-oss:20b model through Ollama. The prompt tells the model to find and read the memo and the case files. It is then instructed to compare every citation from the memo against the cases, check the citations for any errors, classify each citation, and explain any corrections to the user. The program then runs a loop. When the model asks to use one of the tools, the program runs the tool, sends the results back to the model, and asks it to continue. The loop stops once the model writes its citation review, and it has a limit of 50 rounds so the program cannot run indefinitely. The citation review is printed and saved to citation_review.txt. To test the program, I uploaded a fictional memo, four fictional case files, and an answer key. 

Running the Program:
To run the program, open the Example code space. The code space should have the Citation_Checker/files folder, the Final_Project.py, and the answer_key-2.txt. The Citation_Checker/files folder should include case_1.txt, case_2.txt, case_3.txt, case_4.txt, and legal_memo.txt. After opening the code space, click on the Citation_Checker/files folder in Python to ensure it has all necessary files. Then run Final_Porject.py by pressing the start button. The terminal should show "Accessing case files...". When the code has finished running, the citation review will be printed in the terminal and as the citation_review.txt file. 

Evaluation: 
I evaluated the program by running it on a fictional memo and fictional cases. There is an answer key that has the correct answers to the citation review, it can be found under answer_key-2.txt. I started with the provided agent3.py code as the base, and added a larger prompt to direct the model to read and compare the legal memo and the case files. I also added the message "Accessing case files..." when the program is running, as I would press start a second time before the program had finished running and cause a keyboard error. I added a total of 50 possible rounds for the program to stop the risk of the program running indefinitely. My last addition was to have the program write a new file containing the answers. The program's product was difficult to read in the terminal, so I added a with open statement that saves the review to citation_review.txt. The program catches the majority of the errors in the legal memo. I compared the program's output to the answer key. I ran the program multiple times and throughout each run the citation check was able to accurately find 6 out of the 7 errors. In all of the runs, the program caught the Delgado, Okafor holding, Brandt citation, and punitive damage errors. Attempting to add more clarification to the prompt made the inaccuracies worse, and would usually result in the citation review printing false information. Although the program found 6 out of 7 errors each run, its score on the answer key would usually be a 5 or 6 out of 8 because it kept making different mistakes in its recommendations. While the program is useful, its results should still be checked over by an individual to be sure the review is accurate. 




