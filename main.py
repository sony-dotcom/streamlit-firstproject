import streamlit as st
import time

st.title('Streamlit 超入門')
st.write('ブレグレスバーの表示')
'Start!'

latest_iteration = st.empty()
bar = st.progress(0)

for i in range(100):
    latest_iteration.text(f'Iteration{i+1}')
    bar.progress(i+1)
    time.sleep(0.1)

'Done!'

left_column,middle_column,right_column=st.columns(3)
button = left_column.button('真ん中に文字を表示')
if button:
    middle_column.write('ここは真ん中カラム')
right_column.write('ここは右カラム')

expander=st.expander('問い合わせ')
expander.write(
    """ 
## こんにちは
- 今日は暴れようと思います
"""
    )
expander.write(
    """ 
## こんにちは
- 今日は暴れようと思います
"""
    )
expander.write(
    """ 
## こんにちは
- 今日は暴れようと思います
"""
    )
expander.write(
    """ 
## こんにちは
- 今日は暴れようと思います
"""
    )
expander.write(
    """ 
## こんにちは
- 今日は暴れようと思います
"""
    )

    # right_column.write('aaabbb')

# option = st.text_input(
#     'あなたの趣味を教えてください。',
# )
# 'あなたの趣味は：',option,'です'

# condition=st.slider('あなたの今の調子は？',0,25,10)
# 'コンディション：',condition

# if st.checkbox('画像を表示'):
#     img = Image.open('arnold.jpg')
#     st.image(img,caption='T-800',use_container_width=True)

