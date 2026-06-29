import streamlit as st

st.title("Password Analyzer")

password=st.text_input("Enter the password",type="password")

#st.button("Validate")

if st.button("Validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
        
    if len(password)>=8 and upper and lower and digit and special:
        st.success("Strong password..Thank You!")
    else:
        st.error("Invalid Password!")
        if len(password)<8:
            st.write("You need atleast 8 characters")
        if upper==False:
            st.write("Atleast one Upper Case is must")
        if lower==False:
            st.write("Atleast one Lower Case is must")
        if digit==False:
            st.write("Atleast one digit is must")
        if not special:
            st.write("Atleast one Special Character is must")
