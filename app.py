# import streamlit as st
# from ultralytics import YOLO
# from PIL import Image
# import numpy as np
# import cv2
# from skimage import io
# from skimage.feature import blob_log
# import matplotlib.pyplot as plt
# import matplotlib.patches as patches
# import tempfile
# import os

# # Page config
# st.set_page_config(page_title="Tree Detection System", layout="wide")

# # Title
# st.title("🌳 Tree Detection and Counting System")
# st.markdown("Upload an image to detect and count trees using YOLOv8")

# # Sidebar for configuration
# st.sidebar.header("Settings")
# confidence_threshold = st.sidebar.slider("Confidence Threshold", 0.0, 1.0, 0.1, 0.05)
# use_blob_detection = st.sidebar.checkbox("Use Blob Detection (Alternative)", value=False)

# # Load model
# @st.cache_resource
# def load_model(model_path):
#     """Load YOLO model"""
#     try:
#         model = YOLO(model_path)
#         return model
#     except Exception as e:
#         st.error(f"Error loading model: {e}")
#         return None

# # Image preprocessing class
# class ImageSeg:
#     def __init__(self, img_array):
#         self.img = img_array
#         self.threshold = 0
    
#     def RGNull(self):
#         arr = np.array(self.img)
#         greenval = 0
#         count = 0
#         for i in range(len(arr)):
#             for j in range(len(arr[i])):
#                 count += 1
#                 greenval += arr[i][j][1]
#                 arr[i][j][0] = 0
#                 arr[i][j][2] = 0
#         self.threshold = (greenval/count)/1.5
#         return arr
    
#     def IsoGray(self):
#         RGNull_img = self.RGNull()
#         gray_img = cv2.cvtColor(RGNull_img.astype(np.uint8), cv2.COLOR_RGB2GRAY)
#         return gray_img
    
#     def IsoGrayThresh(self):
#         gray_img = self.IsoGray()
#         for i in range(len(gray_img)):
#             for j in range(len(gray_img[i])):
#                 if gray_img[i][j] > self.threshold:
#                     gray_img[i][j] = 255
#                 else:
#                     gray_img[i][j] = 0
#         return gray_img

# def detect_trees_yolo(model, image, conf_threshold):
#     """Detect trees using YOLO model"""
#     results = model.predict(image, conf=conf_threshold)
#     return results

# def detect_trees_blob(img_array):
#     """Detect trees using blob detection"""
#     obj = ImageSeg(img_array)
#     processed_img = obj.IsoGrayThresh()
#     blobs = blob_log(255 - processed_img, max_sigma=30, threshold=0.3)
    
#     # Filter blobs
#     max_dim = max(processed_img.shape)
#     min_dim = min(processed_img.shape)
#     filtered_blobs = [blob for blob in blobs if blob[2] > max_dim/min_dim*3.14]
    
#     return filtered_blobs, processed_img

# # Main app
# def main():
#     # Model path input
#     model_path = st.sidebar.text_input(
#         "Model Path", 
#         "best.pt",
#         help="Path to your trained YOLOv8 model (best.pt)"
#     )
    
#     # Check if model exists
#     if not os.path.exists(model_path):
#         st.warning(f"⚠️ Model not found at: {model_path}")
#         st.info("Please ensure your model file is in the same directory as this script or provide the full path.")
#         st.markdown("""
#         **To download your model from Colab:**
#         ```python
#         from google.colab import files
#         files.download('/best.pt')
#         ```
#         """)
#         return
    
#     # Load model
#     model = load_model(model_path)
#     if model is None:
#         return
    
#     st.success("✅ Model loaded successfully!")
    
#     # File uploader
#     uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])
    
#     if uploaded_file is not None:
#         # Read image
#         image = Image.open(uploaded_file)
#         img_array = np.array(image)
        
#         # Display original image

#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.subheader("Original Image")
#             st.image(image, use_container_width=True)
        
#         with col2:
#             st.subheader("Detection Results")
            
#             if use_blob_detection:
#                 # Blob detection method
#                 with st.spinner("Detecting trees using blob detection..."):
#                     blobs, processed_img = detect_trees_blob(img_array)
                    
#                     # Create visualization
#                     fig, ax = plt.subplots(figsize=(10, 7))
#                     ax.imshow(img_array)
                    
#                     for blob in blobs:
#                         y, x, area = blob
#                         circle = plt.Circle((x, y), area*np.sqrt(2), color='r', fill=False, linewidth=2)
#                         ax.add_patch(circle)
                    
#                     ax.axis('off')
#                     st.pyplot(fig)
#                     plt.close()
                    
#                     st.metric("Trees Detected", len(blobs))
#             else:
#                 # YOLO detection method
#                 with st.spinner("Detecting trees using YOLO..."):
#                     results = detect_trees_yolo(model, img_array, confidence_threshold)
                    
#                     # Display annotated image
#                     for r in results:
#                         im_array = r.plot()
#                         im_rgb = cv2.cvtColor(im_array, cv2.COLOR_BGR2RGB)
#                         st.image(im_rgb, use_container_width=True)
                        
#                         # Display metrics
#                         num_detections = len(r.boxes)
#                         st.metric("Trees Detected", num_detections)
                        
#                         # Show detection details
#                         if num_detections > 0:
#                             with st.expander("Detection Details"):
#                                 for idx, box in enumerate(r.boxes):
#                                     conf = float(box.conf[0])
#                                     st.write(f"Tree {idx+1}: Confidence = {conf:.2%}")
        
#         # Download results
#         if not use_blob_detection and 'results' in locals():
#             with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
#                 for r in results:
#                     im_array = r.plot()
#                     im_rgb = cv2.cvtColor(im_array, cv2.COLOR_BGR2RGB)
#                     im_pil = Image.fromarray(im_rgb)
#                     im_pil.save(tmp_file.name)
                
#                 with open(tmp_file.name, 'rb') as f:
#                     st.download_button(
#                         label="📥 Download Result",
#                         data=f,
#                         file_name="tree_detection_result.jpg",
#                         mime="image/jpeg"
#                     )

# if __name__ == "__main__":
#     main()




"""
Streamlit Tree Detection App using YOLOv8
Run with: streamlit run app.py
"""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io
from ultralytics import YOLO
import tempfile
from pathlib import Path
import plotly.graph_objects as go
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Tree Detection App",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #2E7D32;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🌳 Tree Detection System</h1>', unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Model upload/path
    model_option = st.radio(
        "Model Source:",
        ["Upload Model", "Use Local Path"]
    )
    
    model_path = None
    
    if model_option == "Upload Model":
        uploaded_model = st.file_uploader(
            "Upload best_model.pt",
            type=['pt'],
            help="Upload your trained YOLOv8 model"
        )
        if uploaded_model:
            # Save uploaded model temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pt') as tmp_file:
                tmp_file.write(uploaded_model.read())
                model_path = tmp_file.name
    else:
        model_path = st.text_input(
            "Model Path:",
            value="best_model.pt",
            help="Enter the path to your model file"
        )
    
    st.divider()
    
    # Detection parameters
    st.subheader("🎯 Detection Settings")
    confidence = st.slider(
        "Confidence Threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.25,
        step=0.05,
        help="Minimum confidence for detection"
    )
    
    iou_threshold = st.slider(
        "IoU Threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.6,
        step=0.05,
        help="Intersection over Union threshold"
    )
    
    use_augmentation = st.checkbox(
        "Test-Time Augmentation",
        value=False,
        help="Improves accuracy but slower"
    )
    
    st.divider()
    
    # Display options
    st.subheader("🎨 Display Options")
    show_labels = st.checkbox("Show Labels", value=True)
    show_conf = st.checkbox("Show Confidence", value=True)
    box_thickness = st.slider("Box Thickness", 1, 5, 2)

# Initialize session state
if 'model' not in st.session_state:
    st.session_state.model = None
if 'detection_history' not in st.session_state:
    st.session_state.detection_history = []

# Load model
@st.cache_resource
def load_model(model_path):
    """Load YOLO model with caching"""
    try:
        model = YOLO(model_path)
        return model, None
    except Exception as e:
        return None, str(e)

# Main content
if model_path and Path(model_path).exists():
    # Load model
    with st.spinner("🔄 Loading model..."):
        model, error = load_model(model_path)
    
    if error:
        st.error(f"❌ Error loading model: {error}")
    else:
        st.success("✅ Model loaded successfully!")
        st.session_state.model = model
        
        # Create tabs
        tab1, tab2, tab3, tab4 = st.tabs([
            "📷 Single Image", 
            "📁 Batch Processing", 
            "🎥 Video/Webcam",
            "📊 Analytics"
        ])
        
        # ==================== TAB 1: Single Image ====================
        with tab1:
            st.header("Upload Image for Detection")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                uploaded_file = st.file_uploader(
                    "Choose an image...",
                    type=['jpg', 'jpeg', 'png'],
                    key="single_image"
                )
                
                if uploaded_file:
                    # Load image
                    image = Image.open(uploaded_file)
                    st.image(image, caption="Original Image", use_container_width=True)
                    
                    # Detect button
                    if st.button("🔍 Detect Trees", type="primary", use_container_width=True):
                        with st.spinner("🌳 Detecting trees..."):
                            # Convert PIL to numpy
                            img_array = np.array(image)
                            
                            # Run detection
                            results = model.predict(
                                source=img_array,
                                conf=confidence,
                                iou=iou_threshold,
                                augment=use_augmentation,
                                verbose=False
                            )
                            
                            result = results[0]
                            
                            # Get annotated image
                            annotated = result.plot(
                                labels=show_labels,
                                conf=show_conf,
                                line_width=box_thickness
                            )
                            annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
                            
                            # Store in session state
                            st.session_state.current_result = result
                            st.session_state.annotated_image = annotated_rgb
                            st.session_state.tree_count = len(result.boxes)
                            
                            # Add to history
                            st.session_state.detection_history.append({
                                'filename': uploaded_file.name,
                                'tree_count': len(result.boxes),
                                'confidence': confidence,
                                'timestamp': pd.Timestamp.now()
                            })
            
            with col2:
                if 'annotated_image' in st.session_state:
                    st.image(
                        st.session_state.annotated_image,
                        caption="Detected Trees",
                        use_container_width=True
                    )
                    
                    # Metrics
                    result = st.session_state.current_result
                    tree_count = st.session_state.tree_count
                    
                    st.divider()
                    
                    # Display metrics in columns
                    metric_col1, metric_col2, metric_col3 = st.columns(3)
                    
                    with metric_col1:
                        st.metric("🌳 Trees Detected", tree_count)
                    
                    with metric_col2:
                        if len(result.boxes) > 0:
                            avg_conf = result.boxes.conf.mean().item()
                            st.metric("📊 Avg Confidence", f"{avg_conf:.2%}")
                        else:
                            st.metric("📊 Avg Confidence", "N/A")
                    
                    with metric_col3:
                        img_size = f"{result.orig_shape[1]}x{result.orig_shape[0]}"
                        st.metric("📐 Image Size", img_size)
                    
                    # Detection details
                    if len(result.boxes) > 0:
                        st.divider()
                        st.subheader("🔍 Detection Details")
                        
                        # Create dataframe
                        detection_data = []
                        for idx, box in enumerate(result.boxes):
                            detection_data.append({
                                'Tree #': idx + 1,
                                'Confidence': f"{box.conf.item():.2%}",
                                'X': int(box.xyxy[0][0].item()),
                                'Y': int(box.xyxy[0][1].item()),
                                'Width': int((box.xyxy[0][2] - box.xyxy[0][0]).item()),
                                'Height': int((box.xyxy[0][3] - box.xyxy[0][1]).item())
                            })
                        
                        df = pd.DataFrame(detection_data)
                        st.dataframe(df, use_container_width=True, hide_index=True)
                    
                    # Download button
                    st.divider()
                    
                    # Convert to bytes for download
                    img_pil = Image.fromarray(st.session_state.annotated_image)
                    buf = io.BytesIO()
                    img_pil.save(buf, format='PNG')
                    
                    st.download_button(
                        label="💾 Download Result",
                        data=buf.getvalue(),
                        file_name=f"detected_{uploaded_file.name}",
                        mime="image/png",
                        use_container_width=True
                    )
        
        # ==================== TAB 2: Batch Processing ====================
        with tab2:
            st.header("Batch Image Processing")
            
            uploaded_files = st.file_uploader(
                "Upload multiple images",
                type=['jpg', 'jpeg', 'png'],
                accept_multiple_files=True,
                key="batch_images"
            )
            
            if uploaded_files:
                st.info(f"📁 {len(uploaded_files)} images uploaded")
                
                if st.button("🚀 Process All Images", type="primary"):
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    batch_results = []
                    
                    # Create columns for results
                    cols = st.columns(3)
                    
                    for idx, uploaded_file in enumerate(uploaded_files):
                        # Update progress
                        progress = (idx + 1) / len(uploaded_files)
                        progress_bar.progress(progress)
                        status_text.text(f"Processing {uploaded_file.name}...")
                        
                        # Load and process image
                        image = Image.open(uploaded_file)
                        img_array = np.array(image)
                        
                        # Run detection
                        results = model.predict(
                            source=img_array,
                            conf=confidence,
                            iou=iou_threshold,
                            verbose=False
                        )
                        
                        result = results[0]
                        tree_count = len(result.boxes)
                        
                        # Get annotated image
                        annotated = result.plot(line_width=2)
                        annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
                        
                        # Display in grid
                        col_idx = idx % 3
                        with cols[col_idx]:
                            st.image(annotated_rgb, caption=f"{uploaded_file.name}\n🌳 Trees: {tree_count}")
                        
                        # Store results
                        batch_results.append({
                            'Filename': uploaded_file.name,
                            'Trees Detected': tree_count,
                            'Avg Confidence': f"{result.boxes.conf.mean().item():.2%}" if tree_count > 0 else "N/A"
                        })
                    
                    progress_bar.progress(1.0)
                    status_text.text("✅ Processing complete!")
                    
                    # Summary table
                    st.divider()
                    st.subheader("📊 Batch Summary")
                    
                    summary_df = pd.DataFrame(batch_results)
                    st.dataframe(summary_df, use_container_width=True, hide_index=True)
                    
                    # Summary statistics
                    total_trees = sum([r['Trees Detected'] for r in batch_results])
                    avg_trees = total_trees / len(batch_results)
                    
                    metric_col1, metric_col2, metric_col3 = st.columns(3)
                    with metric_col1:
                        st.metric("Total Trees", total_trees)
                    with metric_col2:
                        st.metric("Avg Trees/Image", f"{avg_trees:.1f}")
                    with metric_col3:
                        st.metric("Images Processed", len(batch_results))
        
        # ==================== TAB 3: Video/Webcam ====================
        with tab3:
            st.header("Video Processing")
            
            video_option = st.radio(
                "Select Input:",
                ["Upload Video", "Webcam (Coming Soon)"]
            )
            
            if video_option == "Upload Video":
                uploaded_video = st.file_uploader(
                    "Upload a video file",
                    type=['mp4', 'avi', 'mov'],
                    key="video_file"
                )
                
                if uploaded_video:
                    # Save video temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                        tmp_file.write(uploaded_video.read())
                        video_path = tmp_file.name
                    
                    st.video(uploaded_video)
                    
                    if st.button("🎬 Process Video", type="primary"):
                        with st.spinner("Processing video... This may take a while"):
                            # Process video
                            cap = cv2.VideoCapture(video_path)
                            
                            # Get video properties
                            fps = int(cap.get(cv2.CAP_PROP_FPS))
                            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                            
                            progress_bar = st.progress(0)
                            frame_placeholder = st.empty()
                            
                            frame_counts = []
                            frame_num = 0
                            
                            # Process every Nth frame for speed
                            frame_skip = 5
                            
                            while cap.isOpened():
                                ret, frame = cap.read()
                                if not ret:
                                    break
                                
                                frame_num += 1
                                
                                if frame_num % frame_skip != 0:
                                    continue
                                
                                # Run detection
                                results = model.predict(
                                    source=frame,
                                    conf=confidence,
                                    verbose=False
                                )
                                
                                result = results[0]
                                tree_count = len(result.boxes)
                                frame_counts.append(tree_count)
                                
                                # Show annotated frame
                                annotated = result.plot()
                                annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
                                frame_placeholder.image(annotated_rgb, channels="RGB")
                                
                                # Update progress
                                progress_bar.progress(frame_num / total_frames)
                            
                            cap.release()
                            
                            st.success("✅ Video processing complete!")
                            
                            # Show statistics
                            avg_trees = np.mean(frame_counts)
                            max_trees = np.max(frame_counts)
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                st.metric("Avg Trees per Frame", f"{avg_trees:.1f}")
                            with col2:
                                st.metric("Max Trees in Frame", max_trees)
            else:
                st.info("🚧 Webcam feature coming soon!")
        
        # ==================== TAB 4: Analytics ====================
        with tab4:
            st.header("Detection Analytics")
            
            if st.session_state.detection_history:
                history_df = pd.DataFrame(st.session_state.detection_history)
                
                # Summary metrics
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Detections", len(history_df))
                with col2:
                    st.metric("Total Trees Found", history_df['tree_count'].sum())
                with col3:
                    st.metric("Avg Trees/Image", f"{history_df['tree_count'].mean():.1f}")
                
                st.divider()
                
                # Chart
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=history_df['filename'],
                    y=history_df['tree_count'],
                    marker_color='green',
                    text=history_df['tree_count'],
                    textposition='outside'
                ))
                
                fig.update_layout(
                    title="Trees Detected per Image",
                    xaxis_title="Image",
                    yaxis_title="Number of Trees",
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                st.divider()
                
                # History table
                st.subheader("Detection History")
                st.dataframe(
                    history_df[['filename', 'tree_count', 'confidence', 'timestamp']],
                    use_container_width=True,
                    hide_index=True
                )
                
                # Clear history button
                if st.button("🗑️ Clear History", type="secondary"):
                    st.session_state.detection_history = []
                    st.rerun()
            else:
                st.info("📊 No detection history yet. Start by detecting trees in the other tabs!")

else:
    st.warning("⚠️ Please load a model to get started!")
    st.info("""
    **How to get started:**
    1. Upload your `best_model.pt` file in the sidebar, OR
    2. Enter the path to your model file
    3. Start detecting trees! 🌳
    """)