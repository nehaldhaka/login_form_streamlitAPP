import streamlit as st 

#header
st.header("Students Management System")

#Title of the app 
st.title("Student CRUD Application")

#subheader of the app 
st.subheader("Manage student records efficiently and effectively.")

#horixontal line
st.markdown("--------------------------------------------------------------------------")

#displaying the text 
st.text("Simple Management System")

#write() - return a text,number,list 
st.write({"Name":"Nehal","Age":19})
st.write([1,5,4])

#displaying formatted text using markdown
st.markdown("### Markdown Features") #heading 
st.markdown("**Returns Bold text**")
st.markdown("*Returns Italic text*")
st.markdown("- Item1\n- Item2")

st.markdown("<h3 style='color:pink'>Hello Kitty</h3>",unsafe_allow_html=True)

#Caption method to add captions
st.caption("This is a caption")

# code() - used to show code snippets - indentation doesnt really matter
st.code("""
    def add(a,b):
        return a+b
        """,language="python")

#latex - used to display mathematical equations
st.latex(r'''
         ax^2+bx+c=0
         ''')

#divider - visual horizontal line separator 

st.divider()

#button - used to create a button 
if st.button("Click"):
    st.write("Button clicked")
    st.success("Operations Successful")
    st.snow()
    st.balloons()

#text input method to get user input 
name=st.text_input("Enter Name")
if name=="":
    st.warning("It cant be empty")
elif name.isalpha():
    st.write("Hello",name)
else:
    st.write("error")


# number input 
num=st.number_input("Enter ID")
st.write(num)

#text_area - for storing feedback or addresses
Address=st.text_area("Enter Address")
st.write(Address)

#check box method - to create checkboxes 
if st.checkbox("I agree with terms and conditions"):
    st.write("Thank you")

#Radio buttons - to create radio buttons 
gender=st.radio("Gender:",("Male","Female","other"))
st.write(gender)

#selectbox - to create dropdown 
country=st.selectbox("Select the country:",("India","USA","UK"))
st.write("Country:",country)

#multiselect - to select multiple operations 

skills=st.multiselect("Skills",["Python","SQL","Java","ML"])
st.write("Selected skills:",skills)

#slider - select value from range 
age=st.slider("Select age:",0,100,19)
st.write(f"I am {age} years old!")

#file_uploader() - used to upload files 
upload=st.file_uploader("Choose a file")
if upload is not None:
    st.success("file upload successfully")
st.divider()

# form method - create a form 

# with is used to belong in single block - python knows that everything that is inside belongs to one specific thing
with st.form ("FORM"):
    name=st.text_input("Name")
    age=st.number_input("Age",10,35)
    submit=st.form_submit_button("Submit")

if submit:
    st.write(name,age)
    st.balloons()
st.divider()

#form_submit_button - it is used to create a submit button inside a form 

with st.form("Login"):
    user=st.text_input("Username")
    passw=st.text_input("password",type="password")
    login = st.form_submit_button("Login")
if login:
    st.success("Login Successful")

st.divider()

#columns method to create columns 

col1,col2,col3=st.columns(3)
with col1:
    st.header("Column 1")
    st.write("This is column 1")
with col2:
    st.header("Column 2")
    st.write("This is column 2")
with col3:
    st.header("Column 3")
    st.write("This is column 3")

#container() - used to create container - this groups elements dynamically

container=st.container()
container.write("Inside container")
container.button("Click Here")

# table - used to display table
data = {
    'Name': ['Nehal', 'Adi', 'Rohit'],
    'Age': [19, 15, 20],
    'Course': ['B.Tech', 'Law', 'BBA']
}
st.table(data)

#sidebar 
st.sidebar.title("Menu")
option=st.sidebar.selectbox ("Choose Page",["Home","About","Contact"])


#cache - u dont have to run pipelines again and again - (fast performance)
@st.cache_data
def load_data():
    return [1,2,3,4]
data=load_data()
st.write(data)

