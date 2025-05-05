from django.shortcuts import render
from django.http import HttpResponse
import os
import joblib



# model1 = os.path.join(os.path.dirname(__file__), "..", "Spam", "myModel.pkl")
# model2 = os.path.join(os.path.dirname(__file__), "..", "Spam", "mySVCModel1.pkl")

# model1 = os.path.abspath(model1)
# model1 = joblib.load(model1)

model1_path = os.path.join(os.path.dirname(__file__), "..", "Spam", "myModel.pkl")
model2_path = os.path.join(os.path.dirname(__file__), "..", "Spam", "mySVCModel1.pkl")  # ✅ yeh line missing thi

model1 = joblib.load(os.path.abspath(model1_path))
model2 = joblib.load(os.path.abspath(model2_path))  # ✅ ab yeh kaam karega




    

# Create your views here.
def index(request):
    return render(request, "index.html")  # 👈 Yeh index.html ko render karega

def checkSpam(request):
    
    if(request.method == "POST"):
        
        algo = request.POST.get("algo")
        rawdata = request.POST.get("rawdata")
        
        
        if(algo == "Algo-1"):
           finalAns = model1.predict([rawdata])[0] 
        elif(algo == "Algo-2"):
           finalAns = model2.predict([rawdata])[0] 

        print(finalAns)
        
        return render(request, 'output.html', {'answer': finalAns})
    else:
        return render(request, 'index.html')
    