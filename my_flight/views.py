from django.http import HttpResponse
from django.shortcuts import render ,redirect
from calculator.forms import userForm
from services.models import Service
from api.models import Student
from rest_framework.renderers import JSONRenderer

from django.views.decorators.csrf import csrf_exempt
from api.serializers import StudentSerializer
from django.http import HttpResponse , JsonResponse
from rest_framework.parsers import JSONParser
 
def myaboutus(request):
    firstname=request.GET.get('Testname')
    data1={
        'cdata':'new paragraph',
        'title':'Home new',
        'bdata':'newbody',
        'clist':['php',"java","Django"],
        "Firstname":firstname
    
        }
        
    return render(request,"aboutus.html",data1)


def mycontactus(request):
    return HttpResponse("""<!DOCTYPE html>
<html lang="en">
<head>
    <title>Network365 Firebase Academy</title>
</head>

<body>

    <h1>Network365 Firebase Academy</h1>

    <table>
        <tr>
            <td>
                Course
            </td>
            <td width="1000"> 
                </td>
            <td>
                
                <img src=https://www.atlasphones.com/cdn/shop/products/6955747377232.jpg?v=1604693455  width="300" height="300"/>
            </td>
            
           
        </tr>
        <tr>
            <td>Practicals</td>
            <td width="1000"> 
                </td>
            <td>
                <img src=https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQAKwq_ifrCODPDKDtA6lNokAdboheu28Dea4sHA7cBow&s=10 width="300" height="300"/>
            </td>
        </tr>
    </table>
     <br>
    

    <h4>Practical Learning in Networking and Technology</h4>

    <ul>
        <li>Learn how to configure Cisco routers and switches.</li>
        <li>Build computer networks.</li>
        <li>Troubleshoot network connectivity.</li>
    </ul>

    <!-- Courses offered at the academy -->
    <h4>Courses and Teaching</h4>

    <ul>
        <li>Networking Fundamentals: IP addressing, network devices, cabling, and the OSI model.</li>
        <li>Cisco Routing: Router configuration, static routes, and routing protocols.</li>
        <li>Cisco Switching: VLANs, trunking, and connecting network segments.</li>
        <li>Network Security: Secure device access and access control lists.</li>
        <li>Firebase Fundamentals: Authentication, databases, and web hosting.</li>
    </ul>

    <!-- Equipment used for practical learning -->
    <h4>Our Lab Equipment</h4>

    <ul>
        <li>Cisco Routers</li>
        <li>Cisco Switches</li>
        <li>Computers</li>
        <li>Console Cables</li>
        <li>Ethernet Cables</li>
    </ul>

    <!-- Ordered list of learning tools -->
    <h4>Our Learning Tools</h4>

    <ol>
        <li>Cisco Packet Tracer</li>
        <li>Physical Cisco routers and switches</li>
        <li>Wireshark</li>
        <li>Visual Studio Code</li>
        <li>Firebase Console</li>
    </ol>

    <h4>Practical Activities</h4>

    <ol>
        <li>Build a small office network.</li>
        <li>Configure IP addresses on routers and computers.</li>
        <li>Create VLANs on a Cisco switch.</li>
        <li>Test connectivity using ping and traceroute.</li>
        <li>Troubleshoot common network problems.</li>
    </ol>

    <!-- Links to learning resources -->
    <h4>Learning Resources</h4>

    <a href="https://www.cisco.com/" target="_blank">Cisco</a>
    <br>

    <a href="https://www.netacad.com/" target="_blank">Cisco Networking Academy</a>
    <br>

    <a href="https://firebase.google.com/" target="_blank">Firebase</a>
    <br>

</body>
</html>""")
def myhistory(request):
    return HttpResponse("""<!DOCTYPE html>
<html lang="en">
 
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ESPN | hockey festivals</title>
 
    <style>
        #main{
            height: 30px;
            width: 500px;
            background-color: rgb(166, 229, 20);
            border: 10px solid red;
            padding: 8px;
            margin: 10px;
            
        }
                .myclass{
            background-color: rgb(49, 49, 109);
            padding: 28px;
            margin: 30px;
            color: aqua;
        }
 
    </style>
    </head>
 
<body>
    <h1 class="myclass">This is h1 tag</h1>
    <h2>This is h2 tag</h2>
    <h3>This is h3 tag</h3>
    <h4>this is h4 tag</h4>
    <h5>This is h5</h5>
    <h6>This is h6 tag</h6>
 
    <p>The p tag defines a paragraph.
        Browsers automatically add a single blank line</p>
    <p>before and after each element</p>
 
    <p> Iron man is a hero</p>
    <p>gfg is best educational website of the world</p>
    <b>This part of the text is highlighted in bold</b>
    <strong>We are using the strong tag to highlight the important part of the text</strong>
    <b>This part of the text2 is also highlighted in bold</b>
 
    <p><strong>Do not switch off the computer</strong></p>
    <!-- <div id="Navigation"> -->
    <nav>
        <!-- lists in html -->
        <h4>List in html structure</h4>
        <h5>Ordered list</h5>
        <ol>
            <!-- ol means ordered lit -->
            <li>Politics</li>
            <!-- li list item -->
            <li>Business</li>
            this is not inside li
            <li>Technology</li>
            <li>Entertainment</li>
        </ol>
 
        <h4>unordered list</h4>
        <ul>
            <li>Local News</li>
            <li>Regional news</li>
            <li>International News</li>
            <li>latest news</li>
            <li>National news</li>
        </ul>
 
        <h1>This is example of hyperlink</h1>
        <a href="https://www.google.com/" target="_blank">Google</a> <br>
        <a href="https://www.ndtv.com/" target="_blank"> NDTV news </a>
        <br><br>
    </nav>
    <!-- </div> -->
 
    <!-- the main content of a web page which is related dircetly to the page's primary purpose -->
    <main>
        <div id="Images_Tables_Main Content">
 
            <img src="https://images.pexels.com/photos/32080246/pexels-photo-32080246.jpeg?cs=srgb&dl=pexels-shubh-gupta-2152097048-32080246.jpg&fm=jpg%22
                alt="image of a puppy sitting" width="300" height="300" style="background-color: blue;">
 
 
            <table cellspacing="10" border="2">
 
                <tr>
                    <td>
                        Books
                    </td>
 
                    <td>
                        Hobbies
                    </td>
 
                    <td>
                        Teachings
                    </td>
                </tr>
 
                <tr>
                    <td>
                        Harry porter
                    </td>
 
                    <td>
                        Football
                    </td>
 
                    <td>
                        Geography
                    </td>
                </tr>
            </table>
 
            <br>
 
            <table cellspacing="30">
 
                <tr>
                    <td style="height: 300px;width: 200px;padding: 2px;background-color: brown;border: 2px solid yellow;">
                        The newtworking part is good and working fine
                    </td>
                    <td width="190">
 
                    </td>
                    <td>
                        <img src="images.jpg" alt="The flower image with yellow and white colours " width="300"
                            height="300" style="background-color: rgb(100, 200, 80); padding: 10px; border: 2px solid black;">
                    </td>
                </tr>
            </table>
    </main>
    <!-- </div> -->
    # div stands for division..it is general purpose container used to group HTML elements

    <div class="myclass" id="main">
    
          this is a padding , margin, border
    </div>
 
    <div class="myclass">
        this is below
    </div>
 
    <div>
        <img src="images.png" alt="" style="background-color: blueviolet; padding: 5px; border: 3px solid blue;">
    </div>
 
    <div>
        <img src="https://upload.wikimedia.org/wikipedia/commons/4/47/PNG_transparency_demonstration_1.png?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail_unscaled&_=20240708155759%22 alt="" style="background-color: blueviolet;">
    </div>
 
    <div>
        <img src="https://www.millbornseeds.com/wp-content/uploads/2018/01/fridge-1-630x630.jpg" style="background-color: aqua; padding: 10px; border: 5px solid green;">
    </div>
</body>
 
</html>""")

def homepage(request):
    return HttpResponse("""welcome to Koenig Solutions   <!DOCTYPE html>
<html lang="en">
 
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Koenig Solutions, a top online IT and Certification Company, offers training to professionals in India, US, UK, and Dubai. Advance your career today!
">
    <title>My forms</title>
 
</head>
 
 
<body>
 
    <form>
        <div>
            <label for="marks">Please enter your marks</label>
            <input type="number" id="marks">
        </div>
 
        <button type="submit" onclick="calculate()">Submit</button>
    </form>
 
    <script>
        function calculate() {
 
            let marks=Number(document.getElementById("marks").value)
            if (marks >= 90) {
                console.log("Grade A")
            }
            else if (marks >= 75) {
                console.log("Grade B")
            }
            else if (marks >= 50) {
                console.log("Pass")
            }
            else {
                console.log("Fail")
            }
 
        }
 
    </script>
</body>
 
</html>""")
# def myforms(request):
#     return render(request,"forms.html")

def myforms(request):
    data={
        "title": "FlightPage",
        "mydata": "Flight_timings"
    }
    return render(request, "forms.html", data)
    
# def calculator(request):
#     output={"addition": "not calculated yet"}
#     try:
#         n1=request.GET['num1']
#         n2=request.GET['num2']
#         print(n1,n2)
#         n1 = int(n1)
#         n2 = int(n2)
#         addition=n1+n2
#         output={"addition": addition}
#         print(addition)
#     except:
#         pass    
#     return render(request, "calculate.html", output)  

def django_template(request):
    addition1=request.GET.get('addition')
    data1={
        'cdata':'new paragraph',
        'title':'Home new',
        'bdata':'newbody',
        'clist':['php',"java","Django"],
        'addition1': addition1
    }
    return render(request, "checkbox.html", data1)
  

# def calculator(request):
#     output={"addition" : "not calculated yet"}
#     try:
#         # n1=request.GET['num1']
#         # n2=request.GET['num2']
#         if (request.method == "POST"):
#             n1=request.POST.get('num1')
#             n2=request.POST.get('num2')
#             print(n1,n2)
#             n1 = int(n1)
#             n2 = int(n2)
#             addition=n1+n2
#             output={"addition": addition}
#             print(addition)
#     except:
#         pass    
#     return render(request, "calculate.html", output)    


# def calculator(request):
#     fn = userForm
#     data1 = {'form':fn}
#     try:
#         # n1=request.GET['num1']
#         # n2=request.GET['num2']
#         if (request.method == "POST"):
#             n1=request.POST.get('num1')
#             n2=request.POST.get('num2')
#             print(n1,n2)
#             n1 = int(n1)
#             n2 = int(n2)
#             addition=n1+n2
#             data1={"addition": addition,
#                 "form":fn
#                    }

#             print(addition)
#             url=f"/checkbox/?addition={addition}"
#             return redirect(url)
#     except:
#         pass    
#     return render(request, "calculate.html", data1) 

def calculator(request):
    fn=userForm()
    try:
#suppose user enters: num1=10 , num2=20, clicks the send button the browser sends these values to
# Django using a POST request. request.POST  contains the submitted information       
        if (request.method == "POST"):
            fn = userForm(request.POST)
            if fn.is_valid():
                obj = fn.save(commit=False)         # we create obj = Calculate(num1=10, num2=20)
                obj.result = obj.num1 + obj.num2    # Calculate result
                obj.save()

            
          
            addition1= obj.result

            print(addition1)
            url = f"/checkbox/?addition={addition1}"

            return redirect(url)
            
    except:
        pass 


    return render(request, "calculate.html", {'form':fn})    








def ourservices(request):

    servicesData3=Service.objects.create(service_icon="JavaScript", service_title="The JavaScript frontend web" , service_des="the uses and applications")
    # servicesData = Service.objects.all()
    services_1=Service.objects.filter()[5]
    #taking a variable servicesdata to get data from models via objects and using the fn all
    data={
        "servicesData" : services_1
        
    }
    return render(request, "ourservices.html", data)
def contactus(request):
    # servicesData1=Service.objects.filter(service_title__icontains="Cisco")
    services_1=Service.objects.filter()[0]
    services_1.service_icon="updated icon"
    services_1.service_title="flights are updated"
    services_1.save()
    servicesData1=Service.objects.filter(service_title__icontains="artificial")
 
    data={
        "servicesData" : services_1
    
    }
    
    
    try:
        delete_variable=Service.objects.get(service_title="updated flight")
        delete_variable.delete()
 
    except Service.DoesNotExist:
        print("Service not found")
    return render(request, "contactus.html", data)


@csrf_exempt
def student_api(request):
    if request.method =="GET":
            stu=Student.objects.all() #django model object
            print(stu)
            print("The type of stu fetched from db is ", type(stu))
            serializer=StudentSerializer(stu, many=True)
            return JsonResponse(serializer.data , safe=False)


    if request.method =="POST":
        data= JSONParser().parse(request)
#JSOnParser converst JSon request body---> python dictionary  
        serializer=StudentSerializer(data=data)      
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data )
        return JsonResponse(serializer.errors, status=400 )

    elif request.method == "PUT":
 
        data = JSONParser().parse(request) #JSONParser() converts it into a Python dictionary
        sid = data.get('id')
        stu = Student.objects.get(id=sid)
 
        serializer = StudentSerializer(stu, data=data, partial=True)
# Here two things are passed:
 
# stu → existing object
# data → new data from request
# Serializer prepares for update.
        if serializer.is_valid():
# This checks:required fields,field types
# model constraints
# serializer validation rules            If everything is correct → True.
            serializer.save()
            json_data = JSONRenderer().render(serializer.data)
            return HttpResponse(json_data, content_type="application/json")
       
        json_data = JSONRenderer().render(serializer.errors)
        return HttpResponse(json_data, content_type="application/json")
        # return JsonResponse(serializer.errors, status=400)



