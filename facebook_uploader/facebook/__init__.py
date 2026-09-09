"""
Facebook Graph API Handler - Upload to Facebook
"""

import requests
from typing import Optional, Dict, Any
from facebook_uploader.config import Config
from facebook_uploader.utils import logger


class FacebookHandler:
    """Handle Facebook Graph API operations"""

    BASE_URL = "https://graph.facebook.com/v18.0"

    def __init__(self):
        """Initialize Facebook API handler"""
        self.access_token = Config.FACEBOOK_ACCESS_TOKEN
        self.page_id = Config.FACEBOOK_PAGE_ID
        self.session = requests.Session()
        logger.info("Facebook handler initialized")

    def upload_story(self, file_path: str, caption: str = '') -> Optional[Dict[str, Any]]:
        """
        Upload video as story to Facebook

        Args:
            file_path: Path to video file
            caption: Story caption

        Returns:
            Response data with story ID or None if error
        """
        try:
            with open(file_path, 'rb') as f:
                files = {'file': f}
                data = {
                    'access_token': self.access_token,
                }

                url = f"{self.BASE_URL}/{self.page_id}/stories"
                response = self.session.post(url, files=files, data=data)

            if response.status_code == 200:
                logger.info(f"Story uploaded successfully: {response.json()}")
                return response.json()
            else:
                logger.error(f"Failed to upload story: {response.text}")
                return None

        except FileNotFoundError:
            logger.error(f"File not found: {file_path}")
            return None
        except Exception as e:
            logger.error(f"Error uploading story: {e}")
            return None

    def upload_reel(self, file_path: str, caption: str = '', thumbnail: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Upload video as reel to Facebook

        Args:
            file_path: Path to video file
            caption: Reel caption/description
            thumbnail: Path to custom thumbnail

        Returns:
            Response data with reel ID or None if error
        """
        try:
            with open(file_path, 'rb') as video_file:
                files = {'file': video_file}
                data = {
                    'access_token': self.access_token,
                    'caption': caption,
                    'upload_phase': 'finish',
                }

                if thumbnail:
                    with open(thumbnail, 'rb') as thumb_file:
                        files['thumb'] = thumb_file
                        url = f"{self.BASE_URL}/{self.page_id}/video_reels"
                        response = self.session.post(url, files=files, data=data)
                else:
                    url = f"{self.BASE_URL}/{self.page_id}/video_reels"
                    response = self.session.post(url, files=files, data=data)

            if response.status_code == 200:
                logger.info(f"Reel uploaded successfully: {response.json()}")
                return response.json()
            else:
                logger.error(f"Failed to upload reel: {response.text}")
                return None

        except FileNotFoundError as e:
            logger.error(f"File not found: {e}")
            return None
        except Exception as e:
            logger.error(f"Error uploading reel: {e}")
            return None

    def get_upload_status(self, video_id: str) -> Optional[Dict[str, Any]]:
        """
        Get upload/processing status of a video

        Args:
            video_id: Facebook video ID

        Returns:
            Video status data or None if error
        """
        try:
            params = {'access_token': self.access_token}
            url = f"{self.BASE_URL}/{video_id}"
            response = self.session.get(url, params=params)

            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Failed to get video status: {response.text}")
                return None

        except Exception as e:
            logger.error(f"Error getting video status: {e}")
            return None

    def delete_video(self, video_id: str) -> bool:
        """
        Delete a video from Facebook

        Args:
            video_id: Facebook video ID

        Returns:
            True if successful, False otherwise
        """
        try:
            params = {'access_token': self.access_token}
            url = f"{self.BASE_URL}/{video_id}"
            response = self.session.delete(url, params=params)

            if response.status_code == 200:
                logger.info(f"Video deleted successfully: {video_id}")
                return True
            else:
                logger.error(f"Failed to delete video: {response.text}")
                return False

        except Exception as e:
            logger.error(f"Error deleting video: {e}")
            return False

    def get_page_info(self) -> Optional[Dict[str, Any]]:
        """
        Get Facebook page information

        Returns:
            Page info or None if error
        """
        try:
            params = {'access_token': self.access_token}
            url = f"{self.BASE_URL}/{self.page_id}"
            response = self.session.get(url, params=params)

            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Failed to get page info: {response.text}")
                return None

        except Exception as e:
            logger.error(f"Error getting page info: {e}")
            return None
