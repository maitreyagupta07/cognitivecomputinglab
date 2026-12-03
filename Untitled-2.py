

from nltk.tokenize import sent_tokenize,word_tokenize
from nltk.corpus import stopwords
STOP=set(stopwords.words("english"))

rows=[]
for _,row in df.iterrows():
    result=process_ticket(row["Ticket_Text"])

    rows.append({
        "Ticket_ID":row["Ticket"]
    })