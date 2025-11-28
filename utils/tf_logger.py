import tensorflow as tf
import numpy as np
import io
from PIL import Image

class Logger(object):
    def __init__(self, log_dir):
        """Create a summary writer logging to log_dir."""
        self.writer = tf.summary.create_file_writer(log_dir)

    def scalar_summary(self, tag, value, step):
        """Log a scalar variable (TensorFlow 2.x)."""
        with self.writer.as_default():
            tf.summary.scalar(tag, value, step=step)
            self.writer.flush()

    def image_summary(self, tag, images, step):
        """Log a list of images (TensorFlow 2.x)."""
        with self.writer.as_default():
            for i, img in enumerate(images):
                # Convert to PNG buffer
                img_pil = Image.fromarray(np.uint8(img))
                buf = io.BytesIO()
                img_pil.save(buf, format='PNG')
                img_bytes = buf.getvalue()

                # Add to summary
                tf.summary.image(f"{tag}/{i}", np.expand_dims(img, 0), step=step)
            self.writer.flush()

    def histo_summary(self, tag, values, step, bins=1000):
        """Log a histogram (TensorFlow 2.x)."""
        with self.writer.as_default():
            tf.summary.histogram(tag, values, step=step)
            self.writer.flush()
