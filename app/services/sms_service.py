import logging
import os
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


class SMSService:
    """Simple local SMS simulator: writes messages to `instance/sms_log.txt`.

    This avoids external dependencies while allowing the app to "send" SMS for
    demo/testing. In future, this can be extended to integrate with Twilio
    or other providers when environment variables and packages are available.
    """

    LOG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'instance', 'sms_log.txt')

    @staticmethod
    def _ensure_instance_dir():
        inst_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'instance')
        try:
            os.makedirs(inst_dir, exist_ok=True)
        except Exception:
            # if we cannot create the instance dir, fallback to cwd
            pass

    @staticmethod
    def send_sms(user, message):
        """Simulate sending an SMS to `user.phone_number`.

        - If `user` has no phone number, do nothing.
        - Append a timestamped entry to `instance/sms_log.txt` and log info.
        """
        if not user or not getattr(user, 'phone_number', None):
            logger.debug('SMS not sent: no phone number for user=%s', getattr(user, 'id', None))
            return False

        SMSService._ensure_instance_dir()
        log_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'instance', 'sms_log.txt')
        try:
            with open(log_path, 'a', encoding='utf-8') as fh:
                fh.write(f"{datetime.now(timezone.utc).isoformat()} | to={user.phone_number} | user_id={user.id} | message={message}\n")
            logger.info('Simulated SMS written for user=%s to=%s', user.id, user.phone_number)
            return True
        except Exception as ex:
            logger.error('Failed to write simulated SMS for user=%s: %s', getattr(user, 'id', None), ex)
            return False

    @staticmethod
    def send_tier_upgrade_sms(user, old_tier, new_tier):
        if not user or not getattr(user, 'phone_number', None):
            return False
        message = (
            f"Congrats {user.first_name}! You've been upgraded from {old_tier} to {new_tier} tier. "
            "Log in to view your new benefits."
        )
        return SMSService.send_sms(user, message)
