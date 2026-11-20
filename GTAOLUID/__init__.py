from gsuid_core.sv import Plugins

from .gtaol_config import CONFIG_PATH
from .utils.downloader import CACHE_DIR
from .utils.helpers.player_data import PLAYER_DATA_DIR

try:
    from gsuid_core.utils.backup.hints import register_backup_path
except ImportError:
    register_backup_path = None

Plugins(
    name="GTAOLUID",
    force_prefix=["gta"],
    allow_empty_prefix=False,
)

if register_backup_path is not None:
    _CUSTOM_BG_PATH = CONFIG_PATH.parent / "bg.jpg"

    register_backup_path("GTAOLUID", CONFIG_PATH, "config", "GTAOLUID 插件配置", True)
    register_backup_path("GTAOLUID", _CUSTOM_BG_PATH, "user_data", "自定义卡片背景图")
    register_backup_path("GTAOLUID", PLAYER_DATA_DIR, "user_data", "玩家查询快照数据")
    register_backup_path("GTAOLUID", CACHE_DIR, "regenerable", "头像与差事图片缓存")
