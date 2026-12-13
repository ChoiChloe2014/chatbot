# 🅲🅷🅰🆃🅱🅾🆃

## 1. About This Project
- This project is a rule-based chatbot, not ai. When you say something to the assistant, the assistant will reply. 
## 2. Features

- 𝑭𝒆𝒂𝒕𝒖𝒓𝒆 1️⃣: When you type "hi" or "hello", the assistant will also greet you.
- 𝑭𝒆𝒂𝒕𝒖𝒓𝒆 2️⃣: When you are hungry and say "i am hungry", the assistant will recommend you one delicious food.
- 𝑭𝒆𝒂𝒕𝒖𝒓𝒆 3️⃣: If you like cats, type "cat picture" and the assistant will send you a cat picture.
- 𝑭𝒆𝒂𝒕𝒖𝒓𝒆 4️⃣: When you type "memo:" and write anything you want to save, assistant will save it.
- 𝑭𝒆𝒂𝒕𝒖𝒓𝒆 5️⃣: When you type "delete memo", assistant will delete all of your memo.
- 𝑭𝒆𝒂𝒕𝒖𝒓𝒆 6️⃣: When you type "show memo", assistant will show you all of your memo.

## 3. Technologies Used

- Language: *Python*
- Libraries / Frameworks: Streamlit

## 4. How to Run

1. Download or clone this repository.
2. Use requirements.txt to install the required libraries.
3. Run the main program.

```bash
streamlit run app.py
```

## 5. Screenshot
<img width="800" height="776" alt="chatbot_jy-ezgif com-video-to-gif-converter (1)" src="https://github.com/user-attachments/assets/4e0197cc-8d23-4eca-92b6-b8c27245af6c" />


## 6. Challenges and Solutions

**Challenge:**  
Changing everything into English in the program. Especially for the memo part, I used slicing but Korean word `메모:` was 3 letters and the English word was `memo:` 5 letters. 
So, in Korean version, the word `메모: hello` came out fine, but in English version, the word came out like `memo:hello`, which saved o: and what you type in.

**Solution:**  
I changed the number of letters for slicing in my code from 3 to 4. 

## 7. What I Learned

- I learned how to use Streamlit in my code. I also learned that rule-base form can be used to make a chatbot.
- I improved on my code skills using Streamlit. It makes coding way easier.
- I learned that even without AI, you can make a chatbot.
