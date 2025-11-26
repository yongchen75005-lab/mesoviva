import streamlit as st
from PIL import Image
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
from datetime import datetime

st.set_page_config(page_title="main", page_icon="🧬",layout="wide",) # === Set page configuration
st.session_state.is_configured = True  # 设置标志

# import mesoviva_analysis
# import mesoviva_demonstration
# import mesoviva_modelling
import os
    
if 'page' not in st.session_state:
    st.session_state.page = 'main'

cwd = os.getcwd()
parent_dir = os.path.dirname(os.getcwd())

# Initialize session state if not already done
if 'current_image' not in st.session_state:
    st.session_state.current_image = None
    # st.session_state.processed_image = None
    # st.session_state.csv_data = None
    # st.session_state.csv_file = None
    # st.session_state.plot_type = "line"
    # st.session_state.x_column = None
    # st.session_state.y_columns = []
    # st.session_state.stats_results = None


# To insert ==========================================================
# youtube_url = 'https://www.youtube.com/watch?v=example'
# st.video("video2.mp4")
# 
#Custom CSS to increase navigation font size
st.markdown("""
<style>
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {font-size: 1.2rem; font-weight: bold; }
    /* Search bar styling */
    .search-container {        margin-bottom: 20px; display: flex;        align-items: strech; }
    /* Language styling */
    .language { margin-left: 5px;}     
    /* Logo styling */
    .logo-container { display: flex; align-items: left;}
    .logo-container img { margin-left: 0px; }
</style> """, unsafe_allow_html=True)

# Function to load and display an image with error handling
def load_image(image_path):
    try:
        return Image.open(image_path)
    except Exception as e:
        st.error(f"Error loading image: {image_path}")
        return None

# Dictionary for multilingual content
content = {
    "en": {
        "main_title": "Mesofluidic Solutions",
        "tabs": ["Main", "Products", "Demonstration", "Analysing", "Modelling", "Resource", "About"],
        "search_placeholder": "Search...",
        "search_button": "Search",
        "english_button": "en",
        "chinese_button": "zh",
        "footer": "© 2025 MesoViva: Empowering mesoscopic explorations. All rights reserved.",

        "main_description": """
        MesoViva provides microfluidic solutions for biomedical research, education, and industrial development, including 
        advanced bioscaffolds, plug-and-play organ-on-chip platforms, and modelling and networking tools. 
        By exploring various sections of our website, you can quickly preview MesoViva’s concepts 
        and opportunities for collaboration. We warmly welcome you and appreciate your visit!""",

        "products_title": "products",
        "products_items": [
            "CulturePatch/Scaffolds",
            "Plug-and-Play Chips",
            "Mesoflow Controllers",
            "Real-time Monitoring",
            "Organ-chip models",
        ],
        
        "demonstration_title": "demonstration",
        "demonstration_items": [
            "Stepper Rocker",
            "P2V2 Flow Controller",         
            "R4V4 Flow Plexer"
            "Impedance Spectromscopy",
            "Optical Microscopy",
        ], 

        "analysing_title": "analysing",
        "analysing_items": [
            "Data Anlaysis",
            "Image Processing",
            "Cell Image Analyzing",
            "Spectral Analyzing",  
            "Machine-Learning"
        ],

        "modelling_title": "modelling",
        "modelling_items": [
            "Flow Behavior",
            "Cell Behavior",
            "Scaffold Behavior",
            "Impedance spectroscopy",
            "Assay Modeling",
        ],

        "featured_news": "Featured News",
        "news_items": ["to be announced"],
        "featured_technology": "Featured Technology",
        "page_title": "Data Analysis tools_img_csv",
        "navigation": "Navigation",
        "select_page": "Select Page",
        "home": "Home",
        "data_tools_img_csv": "Data Analysis tools_img_csv",
        "welcome_title": "Welcome to Data Analysis tools_img_csv Platform",
        "platform_intro": "Platform Introduction",
        "platform_desc": """
        This is a powerful data analysis tools_img_csv platform that provides various data processing and visualization functions.
        
        ### Main Features:
        
        - **CSV Data Analysis**: Import CSV files for data visualization and statistical analysis
        - **Image Processing**: Import images for analysis and processing
        - **Cell Analysis**: Import Cell images for analysis and processing
        Navigate to the "Data Analysis tools_img_csv" page through the sidebar to start using these features.
        """,
        "click_sidebar": "👈 Click 'Data Analysis tools_img_csv' in the sidebar to start",
        "features": "Features",
        "csv_analysis": "CSV Data Analysis",
        "csv_features": """
        - Import CSV files and visualize data
        - Generate various chart types (line charts, bar charts, scatter plots, etc.)
        - Perform basic statistical calculations (mean, median, standard deviation, etc.)
        - Data filtering and transformation
        """,
        "image_processing": "Image Processing",
        "image_features": """
        - Import images in various formats
        - Basic image information analysis
        - Image filters and effects processing
        - Image feature extraction
        """,
        "cell_analysis": "CellAnalysis",
        "cell_features": """
        - Import images in various formats
        - Basic image information analysis
        - Image filters and effects processing
        - Image feature extraction
        """,
        "get_started": "Start Using Data Analysis tools_img_csv"
    },
    "zh": {
        "main_title": "MesoViva 解决方案",
        "tabs": ["主页", "产品", "展示", "分析","模拟", "资源", "关于我们"],
        "search_placeholder": "搜索...",
        "search_button": "搜索",
        "english_button": "英文",
        "chinese_button": "中文",
        "footer": "© 2025 MesoViva: 赋能中尺度探索。保留所有权利。",
        "main_description": """
        MesoViva 提供用于生物医学研究、教育和工业开发的微流控解决方案,包括先进的生物支架、即插即用的器官芯片和类器官平台、以及分析与建膜的网络工具。
        通过浏览我们网站的不同页面，您可以快速了解 MesoViva 的理念及合作机会。我们热烈欢迎您的访问，并衷心感谢您的关注！。""",
        "products_title": "产品",
        "products_items": [
            "即插即用集成芯片",
            "培养贴片和支架",
            "微流控制器",
            "实时监控系统"
            "器官芯片模型",
        ],
        "demonstration_title": "展示",
        "demonstration_items": [
            "步进摇床",
            "P2V2微流程控仪",
            "R4V4流体程控仪"
            "显微成像",
            "电阻抗谱",
        ],
        "analysing_title": "分析",
        "analysing_items": [
            "数据分析",
            "图像分析"
            "细胞图像分析"
            "光谱分析"
            "机器学习"
        ],

        "modelling_title": "模拟",
        "modelling_items": [
            "微流体分析",
            "细胞分析",
            "生物支架分析",
            "电化学分析",
            "药物响应分析"
        ],
        "featured_news": "精选新闻",
        "news_items": ["待公布"],
        "featured_technology": "精选技术",
        # Add more translations as needed for other sections

        "page_title": "数据分析工具",
        "navigation": "导航",
        "select_page": "选择页面",
        "home": "主页",
        "data_tools_img_csv": "数据分析工具",
        "welcome_title": "欢迎使用数据分析工具平台",
        "platform_intro": "平台介绍",
        "platform_desc": """
        这是一个功能强大的数据分析工具平台，提供多种数据处理和可视化功能。
        
        ### 主要功能:
        
        - **CSV数据分析**: 导入CSV文件进行数据可视化和统计分析
        - **图像处理**: 导入图片进行分析和处理
          **细胞分析**: 导入图片进行分析和处理

        通过侧边栏导航到"数据分析工具"页面，开始使用这些功能。
        """,
        "click_sidebar": "👈 点击侧边栏的'数据分析工具'开始使用",
        "features": "功能特点",
        "csv_analysis": "CSV数据分析",
        "csv_features": """
        - 导入CSV文件并进行数据可视化
        - 生成多种图表类型（折线图、柱状图、散点图等）
        - 进行基本统计计算（均值、中位数、标准差等）
        - 数据筛选和转换
        """,
        "image_processing": "图像处理",
        "image_features": """
        - 导入各种格式的图片
        - 图像基本信息分析
        - 图像滤镜和效果处理
        - 图像特征提取
        """,
        "cell_analysis ": "图像处理",
        "cell_features": """
        - 导入各种格式的图片
        - 图像基本信息分析
        - 图像滤镜和效果处理
        - 图像特征提取
        """,
        "get_started": "开始使用数据分析工具"
    }
}

def main(): ######################################################################################

    if 'lang' not in st.session_state:                                            
        st.session_state.lang = 'en'
        lang = st.session_state.lang

    def switch_lang():
        st.session_state.lang = 'zh' if st.session_state.lang == 'en' else 'en' 

    lang = st.session_state.lang
    c = content[lang]
   
    col1, col2, col3  = st.columns([4,6,1])
   
    with col1:
        logo = load_image(parent_dir+"/mesoviva_web_ressource/logo2.png")
        if logo:
            st.image(logo, width=400)
    
    with col2:
        st.title(c["main_title"])

    with col3:    
        st.button("中/EN", on_click=switch_lang) 

    tab1, tab2, tab7 = st.tabs(c["tabs"])
    with tab1:
        st.session_state.page = 'main'
        show_main_page(c)
    with tab2:
        st.session_state.page = 'products'
        show_products_page(lang)
    # with tab3:
    #     st.session_state.page = 'demonstration'
    #     show_demonstration_page(lang) 
    # with tab4:
    #     show_analysing_page(lang)
    # with tab5:
    #     show_modelling_page(lang)
    # with tab6:
    #     show_ressource_page(lang)  ###################################################
    with tab7:
        show_about_page(lang)

    st.markdown("---")
    st.markdown(c["footer"])


def show_main_page(c): # ==================================================================

    st.markdown(c["main_description"])

    solution_col1, solution_col2, solution_col3, solution_col4 = st.columns(4)
    
    with solution_col1:
        st.markdown(f"#### {c['products_title']}")
        bullet_points = "\n".join([f"- {item}" for item in c["products_items"]])
        st.markdown(bullet_points)

    with solution_col2:
        st.markdown(f"#### {c['demonstration_title']}")
        bullet_points = "\n".join([f"- {item}" for item in c["demonstration_items"]])
        st.markdown(bullet_points)
    
    with solution_col3:
        st.markdown(f"#### {c['analysing_title']}")
        bullet_points = "\n".join([f"- {item}" for item in c["analysing_items"]])
        st.markdown(bullet_points)

    with solution_col4:
        st.markdown(f"#### {c['modelling_title']}")
        bullet_points = "\n".join([f"- {item}" for item in c["modelling_items"]])
        st.markdown(bullet_points)

    main_img = load_image(parent_dir+"/mesoviva_web_ressource/featuredTechnology.jpg")
    if main_img:
        st.image(main_img, caption="",use_container_width=True)

def show_products_page(lang):     # =================================================================
    print("in produc")
    if lang == "en":
        #st.title("Mesofluidics")
        st.markdown("""Ranging from cell culture patches and patch integration devices to systems for microflow control and real-time monitoring,
                    MesoViva offers new tools designed based on first principles and tailored to biomedical research, diagnostics, 
                    disease modeling, and regenerative medicine needs. Once a patch is reversibly integrated into a device, pipelines 
                    with standard Luer heads are used to connect the culture media and devices, passing through peristaltic pumps and pinch valves for automatic flow control 
                    and real-time monitoring, thus largely reducing the manpower and condamination risks.""")
        
    else:  # Chinese
        #st.title("生物微流控")
        st.markdown(""" MesoViva 提供从细胞培养贴片和贴片集成设备到微流控制和实时监控系统等先进工具，这些工具基于第一原理设计，并根据生物医学研究、诊断、
                    疾病建模和再生医学需求量身定制。一旦贴片被可逆地集成到芯片中，可用带有标准鲁尔头的管道连接培养基和设备，并通过蠕动泵和电磁夹管阀以进行
                    自动流量控制和实时监控，从而大大减少人力和污染风险。""")

    col1, col2,col3, col4 = st.columns(4) 
    with col1:
        st.markdown("### Plug-and-Play")
        chip_img = load_image(parent_dir+"/mesoviva_web_ressource//ChipPatch.jpg")
        if chip_img:
            st.image(chip_img, caption="Patch integration device", width=250)
        st.markdown("""
        - Fast connection & sample loading
        - Reversible integration 
        - Robust and low cost
        - Simple to easy 
        - Customizable patch design
        """)
    with col2:
        st.markdown("### Stepper rocher")
        chip_img = load_image(parent_dir+"/mesoviva_web_ressource/Rocher.jpg")
        if chip_img:
            st.image(chip_img, caption="Stepper rocker", width=250)
        st.markdown("""
        - Standardalone with rechargeble battery 
        - Parameter setting with display
        - Compact and incubator compatible 
        - Flexcible for difference mountings
        """)
    with col3:
        st.markdown("###  Flow Controller")
        flow_img = load_image(parent_dir+"/mesoviva_web_ressource/P2V2.jpg")
        if flow_img:
            st.image(flow_img, caption="Multi-Channel Flow Controller", width=250)
        st.markdown("""       
        - Multi-channel control
        - Programmable flow patterns
        - Compact and portable design
        - User-friendly interface
        """)
    with col4:
        st.markdown("### Real-time Monitoring")
        edu_img = load_image(parent_dir+"/mesoviva_web_ressource/Imped.jpg")
        if edu_img:
            st.image(edu_img, caption="Real-time Monitoring Systems", width=250)
        st.markdown("""
        - Mltiple channel swicth
        - Compact and standalone
        - Impedance monitoring
        - Other snesors
        """)

    st.markdown("### Culture Patch and Scaffolds")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("##### Monolayer of nanofibers")
        fiber_img = load_image(parent_dir+"/mesoviva_web_ressource/Nanofibers.jpg")
        if fiber_img:
            st.image(fiber_img, caption="Nanofiber Scaffold for Cell Culture", width=250)
        st.markdown("""
        - Aligned or random oriented nanofiber 
        - Ultrathin and highly porous 
        - Biocompatibe and chip integratable 
        - Suitable for crticql culture 
        - Essential for advanced application
        """)

    with col2:
        st.markdown("##### Basement Membrane")
        membrane_img = load_image(parent_dir+"/mesoviva_web_ressource/ABM.png")
        if membrane_img:
            st.image(membrane_img, caption="Basement Membrane", width=250)
        st.markdown("""
        - Biomimetic composition
        - Tunable mechanical properties
        - Transparent for imaging
        - Pre-coated with ECM proteins
        - Compatible with various cell types
        """)
    
    with col3:
        st.markdown("##### Hydrogel Membrane")
        hydrogel_img = load_image(parent_dir+"/mesoviva_web_ressource/CanceWells.PNG")
        if hydrogel_img:
            st.image(hydrogel_img, caption="Multiwell Hydrogel Membrane", width=250)
        st.markdown("""
        - Multiple isolated culture wells
        - Hydrogel composition for 3D culture
        - Compatible with standard plate readers
        - Customizable well dimensions
        - Suitable for high-throughput screening
        """)
    
    with col4:
        st.markdown("##### Perous Membrane")
        hydrogel_img = load_image(parent_dir+"/mesoviva_web_ressource/CanceWells.PNG")
        if hydrogel_img:
            st.image(hydrogel_img, caption="Multiwell Hydrogel Membrane", width=250)
        st.markdown("""
        - Multiple isolated culture wells
        - Hydrogel composition for 3D culture
        - Compatible with standard plate readers
        - Customizable well dimensions
        - Suitable for high-throughput screening
        """)

        # Product Section 2: Organ and Organoids Devices
    st.markdown("### Organ-Organoids Chips")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("##### Diffusion culture")
        organ_img = load_image(parent_dir+"/mesoviva_web_ressource/Alveolar.jpg")
        if organ_img:
            st.image(organ_img, caption="Organ-on-Chip Device", width=250)
        st.markdown("""
        - Patch integrated design
        - Diffusion-based dynamic culture
        - Compartmentalized structure
        - Compatible with various tissue types
        - Suitable for long-term culture
        """)
    with col2:
        st.markdown("##### Barrierr")
        organ_img = load_image(parent_dir+"/mesoviva_web_ressource/EndoSTM.jpg")
        if organ_img:
            st.image(organ_img, caption="Organ-on-Chip Device", width=250)
        st.markdown("""
        - Blood-brain barrier
        - Gut epithelial barrier
        - Lung alveolar barrier
        - Skin barrier
        """)
    with col3:
        st.markdown("##### Organoids")
        imaging_img = load_image(parent_dir+"/mesoviva_web_ressource/Organoids.png")
        if imaging_img:
            st.image(imaging_img, caption="In-situ Imaging and Fluorescence Analysis", width=250)
        st.markdown("""
        - High-resolution imaging
        - Fluorescence capability
        - Time-lapse recording
        - Automated image analysis
        - Compatible with various microscopy techniques
        """)
    with col4:
        st.markdown("##### Spheroids")
        imaging_img = load_image(parent_dir+"/mesoviva_web_ressource/CanceInWell.png")
        if imaging_img:
            st.image(imaging_img, caption="In-situ Imaging and Fluorescence Analysis", width=250)
        st.markdown("""
        - High-resolution imaging
        - Fluorescence capability
        - Time-lapse recording
        - Automated image analysis
        - Compatible with various microscopy techniques
        """)

def show_demonstration_page(c): # ========================是是==========================================
    print("in demo")
    mesoviva_demonstration.demonstration_page(c)

def show_analysing_page(c): # ========================================================================
    mesoviva_analysis.analysis_page(c)

def show_modelling_page(c): # =========================================================================
    mesoviva_modelling.modelling_page(c)

def notesTerms(a,b):
    col1, col2 = st.columns([1,3])
    with col1: 
         st.markdown(a)
    with col2: 
         st.markdown(b)

def tiny_text(text, color="gray", size=10):
    st.markdown(
        f"""<p style="font-size:{size}px;color:{color};margin:0">{text}</p>""",
        unsafe_allow_html=True
    )

def show_ressource_page(lang):  #  ===============================================================
    print(33333)
    # Get content based on language
    if lang == "en":
        st.markdown(""" MesoViva is committed to providing efficient tools and solutions for spreading use and exploration 
                    in several fields. Accordingly, general information on cell culture and microfluidics and responses 
                    to frequently asked questions are displayed, followed by more technical documents and publication references.""")
    else:  # Chinese
        st.markdown(""" MesoViva 致力于提供有效工具和解决方案，以推动它们在多个领域的应用和新的探索。因此，汇集了以下有关细胞培养和微流体的
                    一些基本信息以及对常见问题的回答。还列出了相关产品的技术文档和出版物参考。""")
    
    if lang == "en":
        if st.button("Cell Type",key="loadCellTypes"):     
            df = pd.read_csv(parent_dir+"/mesoviva_web_ressource/cellTypes.csv")
            st.write(df)

        if st.button("Culture Media",key="loadCultureMedia"):    
            df = pd.read_csv(parent_dir+"/mesoviva_web_ressource/cultureMedia.csv")
            st.write(df)

        tiny_text("1) Cell line culture media often contain serum (such as FBS) to provide growth factors and nutrients, "
        "which is suitable for rapidly proliferating immortalized cells. Serum-free media (such as those supplemented "
        "with ITS or B27 supplement) are also becoming increasingly popular for specific experimental needs. "
        "2) iPSCs differentiation media are usually serum-free, with specific growth factors (e.g., BMPs, Wnt inhibitors, "
        "Activin A) added to control the differentiation pathway. N2B27 and B27 are the classic combination in neural differentiation, "
        "while cardiac differentiation often involves small molecules such as CHIR99021 (Wnt agonist)."
        "3) Clinical sample culture media need to adjust the composition according to the sample source (such as tumor, blood, "
        "adipose tissue). FBS is often used in primary culture to provide rich nutrients, but serum-free culture media (such as StemPro) "
        "are more popular in clinical-grade applications to reduce the risk of heterologous contamination.", color="#999",size = 10)
        tiny_text(" ",color="#999",size = 10)
    else:
        if st.button("常用细胞",key="loadCellTypes2"):     
            df = pd.read_csv(parent_dir+"/mesoviva_web_ressource/常用细胞.csv")
            st.write(df)

        if st.button("培养基",key="cultureMedia2"):    
            df = pd.read_csv(parent_dir+"/mesoviva_web_ressource/培养基.csv")
            st.write(df)
            st.markdown('''
            - 细胞系培养基通常含有血清（如 FBS）以提供生长因子和营养，适用于快速增殖的永生化细胞。无血清培养基（如添加 ITS 或 B27 补充剂）也逐渐流行，用于特定实验需求。'
            - iPSCs 分化培养基通常无血清，添加特定生长因子（如 BMPs、Wnt 抑制剂、Activin A）以调控分化路径。N2B27 和 B27 是神经分化中的经典组合，而心肌分化则常涉及 CHIR99021（Wnt 激动剂）等小分子。'
            - 临床样本培养基需根据样本来源（如肿瘤、血液、脂肪组织）调整成分。FBS 常用于初代培养以提供丰富营养，但无血清培养基（如 StemPro）在临床级应用中更受欢迎，以减少异源性污染风险
            ''')
    if st.button("done"):
        pass
    st.divider()
    doc_col1, doc_col2, doc_col3 = st.columns(3)
    
    def textLink(a,b):
        col1, col2 = st.columns([5,1])
        with col1: st.markdown(a)
        with col2: st.markdown(b)
    
    def pdfDownload(a,b):
        col1, col2 = st.columns([5,1])
        with col1: st.markdown(a)
        with col2:
            st.markdown('<a href=00 web download=b> PDF</a>', unsafe_allow_html=True)

    with doc_col1:
        st.markdown("### Product Presentation")
        pdfDownload("- Stepper Rocher","Rocher.pdf")
        pdfDownload("- Fluidic Controller P2V2","P2V2.pdf")
        pdfDownload("- Fluidic Controller P2V2","P4V4.pdf")        
        pdfDownload("- Impedance Meter","impedanceSwitch.pdf")
        pdfDownload("- Sensor master","senserMaster.pdf")
    
    with doc_col2:
        st.markdown("### Technical Notes")
        st.markdown("""
        - Optimizing Flow Rates 
        - Cell Seeding with Culture Patches
        - Device Sterility 
        - Imaging with Microfluidic Devices
        """)
        
    with doc_col3:
        st.markdown("### Publication")
        textLink("- hIPSC-derived cardiac patch","[link](https://www.google.com)")
        textLink("- hIPSC-derived neurons","[link](https://www.google.com)")
        textLink("- hIPSC-derived alveoli","[link](https://www.google.com)")
        textLink("- CTC Capture/Analysis","[link](https://www.google.com)")
        textLink("- Cell Barrier Studies","[link](https://www.google.com)")
        
    # FAQ Section
    st.markdown("## Frequently Asked Questions")
    
    with st.expander("What is mesofluidics ?"):
        st.markdown("""
        Mesofluidics is an emerging term to emphaze te functionality and small scale fluidic systems, 
                    a breakdown based on its typical usage including 1) cell-based assays for Handling larger 
                    cell cultures or tissue models, 2) organ-on-chip or organoids for supporting complex 
                    biological environments with sufficient fluid throughput,3) sensors and actuators 
                    for integrating fluidic components with detection systems at a practical scale, and 
                    4) AI-driven exploration for managing fluidic data or simulations that bridge micro- 
                    and macro-level insights. Therefore, mesofluidics can imply an intermediary role—e.g., 
                    connecting micro-level precision (like microfluidics) with macro-level outcomes 
                    (like industrial processes). It may also suggest a hybrid approach, merging technologies 
                    or disciplines (e.g., bioengineering and network systems).
                    In physics, let us mention the follow persons and their outstanding contributions: B Pascal: Pressure; 
                    I Newton: Viscosity; D. Bernoulli: Hydrodynamics; L Euler: Frictionless fluid; JLM Poiseuille: 
                    Poiseuille's Law; T Young: Young's Equation and Surface Tension Theory; PS Laplace: Laplace Equation 
                    and Capillary Action Insights; CL Navier: Navier-Stokes Equations; GG Stokes: Navier-Stokes 
                    Equations; H Darcy: Darcy’s Law; O Reynolds: Reynolds Number; L Prandtl: Boundary Layer Theory.
                    Besides, one can also mention some smart inventions: Tesla valve, Luer connectors, Dean vortex; 
                    Herringbone Mixers, Wick-Based Pumps, Hagen-Poiseuille Flow Restrictors, T-Junction Droplet Generators, 
                    Quake valves, etc. """)
        
    with st.expander("What are the advantages of using mesofluidic systems for cell culture?"):
        st.markdown("""
        Microfluidic systems offer several advantages for cell culture:
        
        1. Precise control over the cellular microenvironment
        2. Reduced reagent consumption
        3. Possibility for high-throughput experiments
        4. Integration of multiple functions (culture, stimulation, analysis)
        5. More physiologically relevant conditions compared to traditional culture
        6. Real-time monitoring capabilities
        """)
    
    with st.expander("What are the advantages of using organ chip and organ chip for organoids ?"):
        st.markdown("""
                    
                    
        Organ-on-Chips offer several advantages for mimicking the physiological functions of specific organs:
                    
        1. Physiological Relevance: recreating the microenvironment of organs for more accurate models than traditional 2D cell cultures.
        2. Controlled Environment for nutrient delivery and waste removal by to enhance cell behavior and function.
        3. Reduced animal testing with a human-relevant alternative.
        4. High-Throughput Testing by parallel processing in drug screening, toxicity testing, or disease modeling 
        5. Dynamic interactions with multi-organ chips for capturing systemic effects like drug metabolism or toxicity.
        6. Integration with Sensors to monitor real-time responses without disrupting the system.
    
        Organoids are 3D, self-organized structures grown from stem cells that recapitulate the architecture and function of specific organs 
        1. Structural Complexity for 3D mimicking of organization of tissues (e.g., crypt-villus structures in intestinal organoids), 
        2. Cell Diversity with multiple cell types found in the target organ, reflecting its heterogeneity.
        3. Disease Modeling using patient-derived organoids (e.g., from biopsies), enabling personalized medicine research.
        4. Long-Term Culture, allowing studies of development, regeneration, or chronic conditions.
        5. Genetic Manipulation (e.g., CRISPR), facilitating studies of genetic diseases or molecular pathways.

        Advantages of Using Organ-on-Chip with Organoids
        When organoids are integrated into organ-on-chip systems, it leverages the strengths of both technologies, offering unique advantages:
        1. Enhanced Physiological Mimicry: 3D cellular complexity with dynamic flow and mechanical cues 
        2. Improved Nutrient and Oxygen Delivery ensure consistent nutrient supply and waste removal, sustaining larger, healthier organoids.
        3. Real-Time Monitoring with integated sensors can track organoid responses in real time,
        4. Scalability and Reproducibility for reducing inconsistent variability.
        5. Systemic Simulation by multiple organoid-chip systems for drug Development and Toxicity Testing

    In a mesofluidic context, organ-on-chip systems excel at recreating dynamic, functional environments, while organoids provide the 
        cellular and structural complexity of real tissues. Together, they create powerful platforms for research,
        drug discovery, and personalized medicine, surpassing the limitations of either approach alone. 
        In a mesofluidic framework, this hybrid system could further optimize scale and throughput,
            aligning with innovative applications.
    """)
    
    with st.expander("How do I choose the right culture patch for my application?"):
        st.markdown("""
        Selecting the appropriate culture patch depends on several factors:
        
        1. Cell type: Different cells prefer different substrate properties
        2. Application: Consider whether you need cell alignment, 3D culture, or specific cell-cell interactions
        3. Analysis method: Ensure compatibility with your imaging or analysis techniques
        4. Culture duration: Some patches are optimized for long-term culture
        
        Our technical support team can help you select the most suitable culture patch for your specific application.
        """)
    
    with st.expander("What maintenance is required for the flow control systems?"):
        st.markdown("""
        To ensure optimal performance of our flow control systems:
        
        1. Regular cleaning after each use to prevent clogging
        2. Periodic calibration (recommended every 3 months)
        3. Inspection of tubing and connections for wear
        4. Software updates when available
        5. Annual professional maintenance check
        
        Detailed maintenance procedures are provided in the product manual.
        """)
    
    with st.expander("Can I customize the microfluidic chips for my specific research needs?"):
        st.markdown("""
        Yes, we offer customization services for our microfluidic chips:
        
        1. Custom channel geometries
        2. Specialized surface treatments
        3. Integration of sensors or electrodes
        4. Multi-layer designs
        5. Alternative materials for specific applications
        
        Please contact our technical team to discuss your customization requirements.
        """)
    with st.expander("Can I customize the microfluidic systems for my specific research needs?"):
        st.markdown("""
        Yes, we offer customization services for our microfluidic chips:
        
        1. Custom channel geometries
        2. Specialized surface treatments
        3. Integration of sensors or electrodes
        4. Multi-layer designs
        5. Alternative materials for specific applications
        
        Please contact our technical team to discuss your customization requirements.
        """)

def show_about_page(lang): # =====================================================================
    if lang == "en":
        st.markdown("""
        ### About MesoViva
        MesoViva is a Paris-based startup dedicated to addressing emerging challenges in biomedical research and industrial development.
        ### Our Mission
        We aim to advance technology adoption through conceptual innovation, intelligent design, device standardization, and process optimization.
        Our goal is to transform drug development and personalized medicine by pioneering organ-on-chip platforms that more accurately 
        replicate human physiology.
        ### Our Technology
        Drawing inspiration from nature and leveraging extensive research from world-leading laboratories, MesoViva integrates cutting-edge 
        bioscaffolds, microfluidic devices, cell processing, real-time monitoring, and network technologies. This fusion enables us 
        to develop physiologically relevant tissue and organoid models that push the boundaries of biomedical innovation.
        #### Contact Us
        For more information about our products and services, please contact us at mesoviva.paris@gmail.com
        """)
    else: 
        st.markdown("""
        ### 关于MesoViva
        MesoViva 是一家位于巴黎的初创公司，致力于解决生物医学研究和工业发展中出现的挑战。
        ### 我们的使命
        我们旨在通过概念创新、智能设计、器件标准化和流程优化来推动技术应用。
        我们的目标是通过开创能够更准确地复制人体生理学特性的器官芯片平台来改变药物开发和个性化医疗。
        ### 我们的技术
        MesoViva 从自然中汲取灵感，并利用来自世界领先实验室的长期研究，整合了尖端的生物支架、
        微流体设备、细胞处理、实时监控和网络技术。这种融合使我们能够有效开发具有生理特性的细胞组织和类器官模型，
        从而突破生物医学创新的界限。
        #### 联系我们
        有关我们产品和服务的更多信息，请通过 mesoviva.paris@gmail.com 与我们联系。
        """)
 

    if lang == "en":
        st.markdown("### Contact Information")
        st.markdown("""
        **MesoViva Co., Ltd.**

        **Email:** 📞 mesoviva.paris@gmail.com
        """)
        
        st.markdown("### Send Us a Message")
        
        # Contact Form
        with st.form("contact_form"):
            name = st.text_input("Name")
            email = st.text_input("Email")
            subject = st.text_input("Subject")
            message = st.text_area("Message")
            
            # Submit button
            submitted = st.form_submit_button("💬  Send Message")
            if submitted:
                st.success("Thank you for your message! We will get back to you soon.")
    else:  # Chinese
        st.title("联系我们")
        
        st.markdown("## 联系信息")
        st.markdown("""
        **MesoViva 有限公司**

        **电子邮件:** mesoviva.paris@gmail.com
        """)
        
        st.markdown("## 📞  给我们发送消息")
        
        # Contact Form
        with st.form("contact_form"):
            name = st.text_input("姓名")
            email = st.text_input("电子邮件")
            subject = st.text_input("主题")
            message = st.text_area("消息")
            
            # Submit button
            submitted = st.form_submit_button("发送消息")
            if submitted:
                st.success("感谢您的留言！我们将尽快回复您。")
    
    # Social Media Links
    if lang == "en":
        st.markdown("## Connect With Us")
    else:
        st.markdown("## 与我们联系")
    
    social_col1, social_col2, social_col3, social_col4 = st.columns(4)
    
    with social_col1:
        st.button("LinkedIn", key="linkedin_btn", on_click=None)
    
    with social_col2:
        st.button("Twitter", key="twitter_btn", on_click=None)
    
    with social_col3:
        st.button("Facebook", key="facebook_btn", on_click=None)
    
    with social_col4:
        st.button("WeChat", key="wechat_btn", on_click=None)

# def search_content(query):
#     # This is a simple placeholder for search functionality
#     # In a real implementation, you would search through all content
#     if query:
#         st.markdown(f"Search results for: {query}")
#         # Implement actual search logic here

# Run the app
if __name__ == "__main__":
    main()
