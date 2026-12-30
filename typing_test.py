import random
import time
sen1="Python makes coding interesting"
sen2="Python makes programming easier"
sen3="Every expert was once a beginner"
sentences=[sen1,sen2,sen3]
x=random.choice(sentences)
print(x)
words=x.split()
y=len(words)
start=time.time()
typed_text=input("Type the sentence above: ")
end=time.time()
k=end-start
correct=0
mistakes=0
for a,b in zip(x,typed_text):
    if a==b:
        correct+=1
    else:
        mistakes+=1
print("Matching characters: ",correct)
print("Mistakes: ",mistakes)
accuracy=(correct/len(x))*100
print("Accuracy: ",accuracy,"%")
print("Time taken: ",k,"seconds")
z=(y/k)*60
print("Typing speed: ",z," wpm")
file=open("best_score.txt","r")
best=float(file.read())
file.close()
if z>best:
    best=z
    file=open("best_score.txt","w")
    file.write(str(best))
    file.close()
    print("Congratulations! New personal best!")
else:
    print("Keep Practising!")

print("Previous best: ",best,"WPM")