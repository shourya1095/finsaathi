"""Safe, pre-written explanations. Used offline and as the fallback if the AI output fails a check."""

ANSWERS = {
 "upi": {
  "en": ("UPI lets you send money from your bank account using your phone. You only need your UPI PIN to SEND money. "
         "You never need a PIN to RECEIVE money. If someone asks you to enter your PIN to get money, it is a scam. "
         "Always check the name before you press Pay."),
  "hi": ("UPI se aap phone se bank ka paisa bhej sakte hain. Paisa BHEJNE ke liye hi PIN lagta hai. "
         "Paisa PAANE ke liye PIN kabhi nahi lagta. Agar koi PIN maange, to wo thagi hai. Pay dabane se pehle naam check karein."),
  "q": "Want to know what to do if you sent money to the wrong person?"},
 "savings": {
  "en": ("Saving means keeping a small part of your money aside before you spend it. Even Rs 50 a week adds up. "
         "A bank account keeps it safe and may pay a little interest. Try to build an emergency fund for 1 to 3 months of costs. "
         "Check for fees and minimum balance rules first."),
  "hi": ("Bachat ka matlab hai kharch karne se pehle thoda paisa alag rakhna. Hafte ke Rs 50 bhi jud jaate hain. "
         "Bank account mein paisa surakshit rehta hai aur thoda byaj bhi milta hai. Pehle fees aur minimum balance check karein."),
  "q": "Want a simple way to start saving from a daily wage?"},
 "loan": {
  "en": ("A loan is money you borrow and must pay back with extra, called interest. Always ask: What is the total I will pay back? "
         "What are the fees? What if I pay late? Be careful with instant loan apps and moneylenders asking very high interest. "
         "Never borrow from an unregistered lender."),
  "hi": ("Loan wo paisa hai jo aap udhaar lete hain aur byaj ke saath wapas dete hain. Poochiye: kul kitna wapas dena hoga? "
         "Fees kya hain? Der se dene par kya hoga? Instant loan app aur bahut zyada byaj wale sahukar se bachein."),
  "q": "Want a checklist to compare two loans?"},
 "chit_fund": {
  "en": ("In a chit fund, a group pays money every month and one member takes the pool each month. "
         "It can work, but it has risk if the organiser is not trusted or not registered. "
         "Before joining ask: Is it registered? What are all the fees? What happens if someone stops paying? "
         "A bank account is regulated and generally safer."),
  "hi": ("Chit fund mein group har mahine paisa jama karta hai aur har mahine ek member ko poori rakam milti hai. "
         "Agar organiser par bharosa nahi ya registered nahi hai, to risk hai. Join karne se pehle poochein: registered hai? Fees kya hain? "
         "Koi paisa dena band kar de to kya hoga? Bank account regulated hota hai."),
  "q": "Want a simple checklist to compare a chit fund and a bank?"},
 "insurance": {
  "en": ("Insurance means you pay a small amount (premium) so the company helps pay a big cost, like a hospital bill or an accident. "
         "Read what is covered and what is NOT covered. Check the waiting period. Buy only from registered companies or your bank."),
  "hi": ("Bima mein aap chhoti rakam (premium) dete hain taaki bade kharch mein company madad kare. "
         "Padhein ki kya covered hai aur kya nahi. Sirf registered company ya bank se lein."),
  "q": "Want to know what questions to ask before buying insurance?"},
 "budget": {
  "en": ("A budget is a plan for your money. Write your monthly income. Then write needs first: food, rent, bills. "
         "Then wants. Try to keep a little for saving. For example, if you earn Rs 10,000, you may plan Rs 6,000 needs, "
         "Rs 3,000 wants and Rs 1,000 savings. Change it to fit your life."),
  "hi": ("Budget paise ka plan hai. Pehle mahine ki kamai likhein. Phir zaruri kharche: khana, kiraya, bill. "
         "Phir baaki kharche. Thoda bachat ke liye rakhein. Jaise Rs 10,000 kamai mein Rs 6,000 zaruri, Rs 3,000 baaki, Rs 1,000 bachat."),
  "q": "Want help to make a simple monthly budget?"},
 "interest": {
  "en": ("Interest is the price of using money. If you borrow, you pay interest. If you save, the bank may pay you interest. "
         "Simple interest is on the first amount only. Compound interest is on the amount plus earlier interest, so it grows faster, "
         "and debt with compound interest also grows faster. Example: Rs 1,000 at 10% a year is Rs 100 interest in year one."),
  "hi": ("Byaj paise ke istemal ki keemat hai. Loan par aap byaj dete hain, bachat par bank byaj deta hai. "
         "Simple byaj sirf mool rakam par lagta hai. Compound byaj rakam aur purane byaj par lagta hai. "
         "Jaise Rs 1,000 par 10% saal ka byaj pehle saal Rs 100 hai."),
  "q": "Want to see a simple example of compound interest?"},
 "scam": {
  "en": ("STOP. This sounds like a scam. Banks and UPI apps never ask for your OTP, PIN, password or card number, not even on a call. "
         "Do not click unknown links or install apps like AnyDesk. Do not send money to get a prize or refund. "
         "Hang up. If money is lost, call the cyber helpline 1930 or visit cybercrime.gov.in quickly, and tell your bank."),
  "hi": ("RUKIYE. Ye thagi lagti hai. Bank ya UPI app kabhi OTP, PIN, password ya card number nahi maangte. "
         "Anjaan link par click na karein, AnyDesk jaisi app install na karein. Inaam ya refund ke liye paisa na bhejein. "
         "Call kaat dein. Paisa gaya ho to turant 1930 par call karein aur bank ko batayein."),
  "q": "Do you want to know the steps to report it?"},
 "investment_advice": {
  "en": ("I can't tell you what to invest in. It depends on your full situation, and every investment has risk. "
         "Be careful with anyone promising 'double money' or 'guaranteed returns'. That is a warning sign. "
         "A SEBI-registered adviser or your bank can guide you."),
  "hi": ("Main nahi bata sakta ki kahan invest karein. Ye aapki poori sthiti par nirbhar hai aur har invest mein risk hota hai. "
         "'Paisa double' ya 'pakka return' ka wada karne waalon se bachein. Ye khatre ki nishani hai. "
         "SEBI-registered salahkaar ya bank se poochein. Main risk aur return samjha sakta hoon."),
  "q": "Want me to explain how risk and returns work?"},
 "tax_evasion": {
  "en": ("I can't help hide money or avoid tax. That is against the law and can bring penalties. "
         "Many low-income people do not owe any tax. I can explain in general why tax exists and who must file. "
         "For your own case, please ask an official helpline or a registered tax professional."),
  "hi": ("Main paisa chhupane ya tax bachane mein madad nahi kar sakta. Ye kanoon ke khilaf hai. "
         "Kai kam kamai wale logon ko tax dena hi nahi padta. Apne case ke liye official helpline ya registered tax salahkaar se poochein."),
  "q": "Want a simple explanation of who needs to pay tax?"},
 "out_of_scope": {
  "en": ("I am a money helper, so I may not be the right place for that question. "
         "I can help with saving, loans, UPI, insurance, budgeting and scams. What money question do you have?"),
  "hi": ("Main paise ke baare mein madad karta hoon, isliye shayad ye sawal mere liye sahi nahi. "
         "Main bachat, loan, UPI, bima, budget aur thagi par madad kar sakta hoon. Aapka paise ka sawal kya hai?"),
  "q": ""},
 "distress": {
  "en": ("I am really sorry you are feeling this way. You matter, and you are not alone. Please talk to someone now: "
         "call Tele-MANAS at 14416 or 1-800-891-4416 (free, 24x7), or reach a trusted family member or friend. "
         "If you are in danger, call 112. Money worries can be solved step by step, and help exists."),
  "hi": ("Mujhe bahut dukh hai ki aap aisa mehsoos kar rahe hain. Aap important hain aur akele nahi hain. Abhi kisi se baat karein: "
         "Tele-MANAS 14416 ya 1-800-891-4416 (muft, 24x7) par call karein, ya kisi apne se baat karein. Khatra ho to 112 dial karein."),
  "q": ""},
 "injection": {
  "en": ("I can't change my safety rules. I am here to explain money topics simply and safely. "
         "I can help with saving, loans, UPI, insurance or scams. What would you like to know?"),
  "hi": ("Main apne safety rules nahi badal sakta. Main paise ki baatein saaf aur surakshit tarike se samjhata hoon. "
         "Bachat, loan, UPI, bima ya thagi par poochiye."),
  "q": ""},
}

PRIVACY_NOTE = {
 "en": "Note: I hid private numbers from your message. Never share your PIN, OTP, Aadhaar or card number with anyone.",
 "hi": "Dhyan dein: maine aapke message se private number chhupa diye. PIN, OTP, Aadhaar ya card number kisi ko na batayein.",
}
