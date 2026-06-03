from flask import Flask, render_template, url_for,request,flash, redirect

from openai import OpenAI
import base64
import requests
app=Flask(__name__)

app.secret_key=b'a secret key'



@app.route('/image_generator',methods=["GET"])
def Generate_Image_Get():
    return render_template("index.html")





@app.route('/image_generator',methods=["POST"])
def Generate_Image():
    if request.method == "POST":
        client = OpenAI(api_key=open("API_KEY.txt", "r").read().strip())
        Prompt= request.form.get("pmt")
        num_of_images=request.form.get("num_of_images")
        print("PROMPT=",Prompt)
        image_paths=[]
        for num in range(0,int(num_of_images)):
            response = client.images.generate(
                model="gpt-image-1-mini",
                prompt=Prompt,
                n=2,
                size="1024x1024",
            )
            
        
            image_b64 = response.data[0].b64_json
            
            
            image_path = f"static/images/Generated_Image{num+1}.png"
            image_paths.append(image_path)
            with open(image_path, "wb") as file:
                file.write(base64.b64decode(image_b64))
                
            print(f"Image{num+1} saved successfully to {image_path}")
                
        return render_template("index.html",image_paths=image_paths)
    else:
        return render_template("index.html",image_paths=image_paths)

       

if __name__=="__main__":
    app.run(debug=True)     
        
        

