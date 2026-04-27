import streamlit as st
import math
import numpy as np
import matplotlib.pyplot as plt

st.title("Differential Equations Solutions")
st.header(r"The function is $\frac{d^2 y}{dx^2} + a \frac{dy}{dx} + by = 0$")



col1,col2=st.columns(2)
with col1:
    st.subheader("*Values for a and b*")
    a = st.slider("a", -10.0, 10.0, 1.0,step=0.5)
    b = st.slider("b", -10.0, 10.0, 0.0, step=0.5)
    d=a*a-4*b

with col2:
    x = np.linspace(-10, 10, 200)
    st.subheader("*Constants for solutions*")
    c1 = st.slider("c1", -10, 10, 1)
    c2 = st.slider("c2", -10, 10, 0)



col1a,col2a=st.columns(2)
with col1a:
    st.header("Current discriminant")
    st.title(d)
with col2a:
    col1b,col2b=st.columns(2)
    with col1b:
        dis=st.number_input("Expected discriminant")
    with col2b:
        a_val=st.number_input("Value of *a*")
    st.metric(label="Value of *b*",value=((a_val**2-dis)/4))



st.header("Solutions")
if(d>0):
    m1=(-a+math.sqrt(d))/2
    m2=(-a-math.sqrt(d))/2
    y=c1*np.exp(m1*x)+c2*np.exp(m2*x)
elif(d==0):
    m=-a/2
    y=(c1+x*c2)*np.exp(m*x)
else:
    alpha=-a/2
    beta=math.sqrt(-d)/2
    y = np.exp(alpha*x)*(c1*np.cos(beta*x)+c2*np.sin(beta*x))



fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_xlabel("x")
ax.set_ylabel("y")
if(d>0):
    if(c2>0):
        ax.set_title(fr"$y = {c1} e^{{{m1:.2f}x}} + {c2} e^{{{m2:.2f}x}}$")
    else:
        ax.set_title(fr"$y = {c1} e^{{{m1:.2f}x}} - {-c2} e^{{{m2:.2f}x}}$")
elif(d==0):
    if(c2>0):
        ax.set_title(fr"$y = ({c1}+{c2}x) e^{{{m:.2f}x}}$")
    else:
        ax.set_title(fr"$y = ({c1}-{-c2}x) e^{{{m:.2f}x}}$")
else:
    if(c2>0):
        ax.set_title(fr"$y = e^{{{alpha:.2f}x}}\left({c1}\cos({beta:.2f}x) + {c2}\sin({beta:.2f}x)\right)$")
    else:
        ax.set_title(fr"$y = e^{{{alpha:.2f}x}}\left({c1}\cos({beta:.2f}x) - {-c2}\sin({beta:.2f}x)\right)$")
max_x = max(abs(x.min()), abs(x.max()))
ax.set_xlim(-max_x, max_x)
max_y = max(abs(y.min()), abs(y.max()))
ax.set_ylim(-max_y, max_y)
st.pyplot(fig)



st.subheader(r"Given differential equation: $\frac{d^2 y}{dx^2} + a \frac{dy}{dx} + by = 0$")
cols1c,cols2c=st.columns(2)
with cols2c:
    st.subheader(r"$a, b =$ *constant*")
st.subheader(r"Putting $y = e^{mx}, m =$ *constant*")
st.subheader(r"We get Auxiliary Equation: $m^{2} + am + b = 0$, and solving for $m$, we get 2 roots: $m_1$ and $m_2$")
st.title("When the roots are...")


cola,colb,colc=st.columns(3)
with cola:
    if(d>0):
        st.markdown("""
        <div style="
            border: 5px solid #888;
            border-radius: 70px;
            padding: 15px;
            margin: 10px 0;
            border-color: green;
        ">
            <h3>Real, Distinct</h3>
            <p><b>The solution is:</b><br> y = c<sub>1</sub>e<sup>m<sub>1</sub>x</sup> + c<sub>2</sub>e<sup>m<sub>2</sub>x</sup> <br> <h5>Here, m<sub>1</sub> ≠ m<sub>2</sub><br>i.e. Distinct</h5></p>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
            border: 2px solid #888;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            border-color: orange;
        ">
            <h3>Real, Distinct</h3>
            <p><b>The solution is:</b><br> y = c<sub>1</sub>e<sup>m<sub>1</sub>x</sup> + c<sub>2</sub>e<sup>m<sub>2</sub>x</sup> <br> <h5>Here, m<sub>1</sub> ≠ m<sub>2</sub><br>i.e. Distinct</h5></p>
        </div>""", unsafe_allow_html=True)
with colb:
    if(d==0):
        st.markdown("""
        <div style="
            border: 5px solid #888;
            border-radius: 70px;
            padding: 15px;
            margin: 10px 0;
            border-color: green;
        ">
            <h3>Real, Equal</h3>
            <p><b>The solution is:</b><br> y = (c<sub>1</sub> + c<sub>2</sub>x) e<sup>mx</sup> <br><h5>Here, the only solution is m</h5> </p>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
            border: 2px solid #888;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            border-color: orange;
        ">
            <h3>Distinct, Real</h3>
            <p><b>The solution is:</b><br> y = (c<sub>1</sub> + c<sub>2</sub>x) e<sup>mx</sup> <br><h5>Here, the only solution is m</h5> </p>
        </div>""", unsafe_allow_html=True)
with colc:
    if(d<0):
        st.markdown("""
        <div style="
            border: 4px solid #888;
            border-radius: 70px;
            padding: 15px;
            margin: 10px 0;
            border-color: green;
        ">
            <h3>Complex</h3>
            <p><b>The solution is:</b><br> y = e<sup>αx</sup>(c<sub>1</sub><i>cos</i>(βx) + c<sub>2</sub><i>sin</i>(βx)) <br><h5>Here, the 2 solutions are <i>α ± iβ</i></h5> </p>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
            border: 2px solid #888;
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            border-color: orange;
        ">
            <h3>Complex</h3>
            <p><b>The solution is:</b><br> y = e<sup>αx</sup>(c<sub>1</sub><i>cos</i>(βx) + c<sub>2</sub><i>sin</i>(βx)) <br><h5>Here, the 2 solutions are <i>α ± iβ</i></h5> </p>
        </div>""", unsafe_allow_html=True)