import streamlit as st

from database import register_user, login_user


def signup_page():

    st.markdown("""
    <div style="
    background:linear-gradient(90deg,#16A34A,#15803D);
    padding:20px;
    border-radius:15px;
    text-align:center;
    margin-bottom:20px;
    ">

    <h2 style="color:white;">
    📝 Create New Account
    </h2>

    <p style="color:white;">
    Register for Smart Campus Resource Optimizer
    </p>

    </div>
    """, unsafe_allow_html=True)

    fullname = st.text_input(

        "👤 Full Name",

        placeholder="Enter your full name",

        key="signup_name"

    )

    email = st.text_input(

        "📧 Email Address",

        placeholder="Enter your email",

        key="signup_email"

    )

    password = st.text_input(

        "🔑 Password",

        type="password",

        key="signup_password"

    )

    role = st.selectbox(

        "🎓 Select Role",

        [

            "Student",

            "Faculty",

            "Admin"

        ],

        key="signup_role"

    )

    if st.button(

        "✅ Create Account",

        use_container_width=True

    ):

        if fullname == "" or email == "" or password == "":

            st.warning(
                "Please fill all fields."
            )

            return

        success = register_user(

            fullname,

            email,

            password,

            role

        )

        if success:

            st.success(
                "✅ Account created successfully!"
            )

        else:

            st.error(
                "❌ Email already exists."
            )


def login_page():

    st.markdown("""
    <div style="
    background:linear-gradient(90deg,#2563EB,#1E40AF);
    padding:20px;
    border-radius:15px;
    text-align:center;
    margin-bottom:20px;
    ">

    <h2 style="color:white;">
    🔐 Welcome Back
    </h2>

    <p style="color:white;">
    Login to Smart Campus Resource Optimizer
    </p>

    </div>
    """, unsafe_allow_html=True)

    email = st.text_input(

        "📧 Email Address",

        placeholder="Enter your email",

        key="login_email"

    )

    password = st.text_input(

        "🔑 Password",

        type="password",

        key="login_password"

    )

    if st.button(

        "🚀 Sign In",

        use_container_width=True

    ):

        if email == "" or password == "":

            st.warning(
                "Please fill all fields."
            )

            return None

        user = login_user(

            email,

            password

        )

        if user:

            st.success(
                f"Welcome {user[1]} 🎉"
            )

            return user

        else:

            st.error(
                "❌ Invalid Email or Password"
            )

            return None

    return None