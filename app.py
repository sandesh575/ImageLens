
import streamlit as st
import matplotlib.pyplot as plt
import warnings
import logging

from PIL import Image, UnidentifiedImageError
from io import BytesIO

from analyzer import analyze_image
from chart_generator import create_color_histogram
from image_transformer import apply_transformation
from report_generator import create_json_report, create_csv_report


# =====================================
# 1. SECURITY CONFIGURATION
# =====================================

MAX_UPLOAD_BYTES = 10 * 1024 * 1024
MAX_IMAGE_PIXELS = 40_000_000

# Protect against excessively large images
Image.MAX_IMAGE_PIXELS = MAX_IMAGE_PIXELS

# Convert Pillow's decompression warning into an error
warnings.simplefilter(
    "error",
    Image.DecompressionBombWarning
)


# =====================================
# 2. CONFIGURE WEBPAGE
# =====================================

st.set_page_config(
    page_title="ImageLens",
    page_icon="🖼️",
    layout="wide"
)


# =====================================
# 3. CACHED IMAGE ANALYSIS
# =====================================

@st.cache_data(show_spinner="Analyzing image...")
def cached_analyze_image(image_bytes):

    with Image.open(BytesIO(image_bytes)) as cached_image:

        cached_image.load()

        return analyze_image(cached_image)


# =====================================
# 4. APPLICATION HEADING
# =====================================

st.title("ImageLens - Image Analyzer")

st.write(
    "Upload an image to explore its properties, "
    "analyse colours and perform transformations."
)

st.info(
    "Supported formats: PNG, JPG, JPEG, BMP, GIF and WEBP. "
    "Maximum upload size: 10 MB."
)


# =====================================
# 5. IMAGE UPLOAD
# =====================================

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["png", "jpg", "jpeg", "bmp", "gif", "webp"],
    max_upload_size=10
)


if uploaded_file is None:

    st.info("Please upload an image to continue.")

else:

    try:

        # =====================================
        # 6. CHECK UPLOAD SIZE
        # =====================================

        if uploaded_file.size > MAX_UPLOAD_BYTES:

            st.error("Image exceeds the 10 MB upload limit.")

            st.stop()

        image_bytes = uploaded_file.getvalue()

        # =====================================
        # 7. OPEN AND VALIDATE IMAGE
        # =====================================

        with Image.open(BytesIO(image_bytes)) as image:

            # Check actual image format
            allowed_formats = {
                "PNG", "JPEG", "BMP", "GIF", "WEBP"
            }

            image_format = (
                image.format or "Unknown"
            ).upper()

            if image_format not in allowed_formats:

                st.error("Unsupported image format.")

                st.stop()

            # Check dimensions before loading pixels
            width, height = image.size

            if width <= 0 or height <= 0:

                st.error("Invalid image dimensions.")

                st.stop()

            if width * height > MAX_IMAGE_PIXELS:

                st.error(
                    "Image dimensions exceed the allowed "
                    "40 million pixel limit."
                )

                st.stop()

            # Load image data
            image.load()

            colour_mode = image.mode

            # =====================================
            # 8. IMAGE ANALYSIS WITH CACHING
            # =====================================

            analysis = cached_analyze_image(image_bytes)

            st.subheader("Image Preview")

            st.image(
                BytesIO(image_bytes),
                caption=uploaded_file.name,
                width="stretch"
            )

            # =====================================
            # 9. IMAGE INFORMATION
            # =====================================

            st.subheader("Image Information")

            col1, col2, col3 = st.columns(3)

            col1.metric("Width", f"{width:,} px")
            col2.metric("Height", f"{height:,} px")
            col3.metric("Format", image_format)

            st.write("Colour Mode:", colour_mode)

            # =====================================
            # 10. IMAGE ANALYSIS
            # =====================================

            st.subheader("Image Analysis")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Pixels",
                f'{analysis["total_pixels"]:,}'
            )

            col2.metric(
                "Average Red",
                analysis["average_red"]
            )

            col3.metric(
                "Average Green",
                analysis["average_green"]
            )

            st.metric(
                "Average Blue",
                analysis["average_blue"]
            )

            st.success(
                "Image analysis completed successfully!"
            )

            # =====================================
            # 11. RGB COLOUR HISTOGRAM
            # =====================================

            st.subheader("RGB Colour Distribution")

            fig = create_color_histogram(image)

            try:

                st.pyplot(
                    fig,
                    width="stretch"
                )

            finally:

                plt.close(fig)

            # =====================================
            # 12. IMAGE TRANSFORMATION CONTROLS
            # =====================================

            st.subheader("Image Transformation Studio")

            operation = st.selectbox(
                "Choose a transformation",
                [
                    "Original",
                    "Grayscale",
                    "Resize",
                    "Rotate",
                    "Center Crop"
                ]
            )

            scale_percent = 50
            angle = 90
            crop_percent = 80

            if operation == "Resize":

                scale_percent = st.slider(
                    "Image scale (%)",
                    min_value=10,
                    max_value=200,
                    value=50,
                    step=10
                )

            elif operation == "Rotate":

                angle = st.slider(
                    "Rotation angle",
                    min_value=-180,
                    max_value=180,
                    value=90,
                    step=15
                )

            elif operation == "Center Crop":

                crop_percent = st.slider(
                    "Percentage of image to retain",
                    min_value=40,
                    max_value=100,
                    value=80,
                    step=5
                )

            # =====================================
            # 13. APPLY TRANSFORMATION
            # =====================================

            transformed_image = apply_transformation(
                image,
                operation,
                scale_percent,
                angle,
                crop_percent
            )

            try:

                st.subheader("Transformed Image")

                st.image(
                    transformed_image,
                    caption=operation,
                    width="stretch"
                )

                # =====================================
                # 14. PREPARE IMAGE DOWNLOAD
                # =====================================

                download_buffer = BytesIO()

                download_image = transformed_image

                if download_image.mode not in (
                    "RGB", "RGBA", "L", "LA"
                ):

                    download_image = download_image.convert("RGB")

                try:

                    download_image.save(
                        download_buffer,
                        format="PNG"
                    )

                finally:

                    if download_image is not transformed_image:
                        download_image.close()

                st.download_button(
                    label="Download Transformed Image",
                    data=download_buffer.getvalue(),
                    file_name="imagelens_processed.png",
                    mime="image/png",
                    key="download_image"
                )

                # =====================================
                # 15. PREPARE ANALYSIS REPORT
                # =====================================

                report = {

                    "image": {
                        "filename": uploaded_file.name,
                        "format": image_format,
                        "width": int(width),
                        "height": int(height),
                        "colour_mode": colour_mode
                    },

                    "analysis": analysis,

                    "transformation": {
                        "operation": operation,
                        "output_width": transformed_image.width,
                        "output_height": transformed_image.height
                    }
                }

                # =====================================
                # 16. GENERATE JSON AND CSV
                # =====================================

                json_data = create_json_report(report)

                csv_data = create_csv_report(report)

                # =====================================
                # 17. DOWNLOAD ANALYSIS REPORTS
                # =====================================

                st.subheader("Download Analysis Reports")

                col1, col2 = st.columns(2)

                with col1:

                    st.download_button(
                        label="Download JSON Report",
                        data=json_data,
                        file_name="imagelens_report.json",
                        mime="application/json",
                        key="download_json"
                    )

                with col2:

                    st.download_button(
                        label="Download CSV Report",
                        data=csv_data,
                        file_name="imagelens_report.csv",
                        mime="text/csv",
                        key="download_csv"
                    )

            finally:

                transformed_image.close()

    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombWarning,
        Image.DecompressionBombError
    ) as error:

        logging.exception("ImageLens image processing failed")

        st.error(
            "Unable to process this image. "
            "Please upload a valid supported image "
            "within the allowed size and dimensions."
        )
