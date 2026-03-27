from .bandit.config import BanditEnvConfig
from .bandit.env import BanditEnv
from .countdown.config import CountdownEnvConfig
from .countdown.env import CountdownEnv
from .frozen_lake.config import FrozenLakeEnvConfig
from .frozen_lake.env import FrozenLakeEnv
from .lean.config import LeanEnvConfig
from .lean.env import LeanEnv
from .sudoku.config import SudokuEnvConfig
from .sudoku.env import SudokuEnv
from .deepcoder.config import DeepCoderEnvConfig
from .deepcoder.env import DeepCoderEnv
from .game_2048.config import Game2048EnvConfig
from .game_2048.env import Game2048Env
from .rubikscube.config import RubiksCube2x2Config
from .rubikscube.env import RubiksCube2x2Env


REGISTERED_ENVS = {
    'bandit': BanditEnv,
    'countdown': CountdownEnv,
    'frozen_lake': FrozenLakeEnv,
    'lean': LeanEnv,
    'deepcoder': DeepCoderEnv,
    'sudoku': SudokuEnv,
    'game_2048': Game2048Env,
    'rubikscube': RubiksCube2x2Env,
}

REGISTERED_ENV_CONFIGS = {
    'bandit': BanditEnvConfig,
    'countdown': CountdownEnvConfig,
    'frozen_lake': FrozenLakeEnvConfig,
    'deepcoder': DeepCoderEnvConfig,
    'lean': LeanEnvConfig,
    'sudoku': SudokuEnvConfig,
    'game_2048': Game2048EnvConfig,
    'rubikscube': RubiksCube2x2Config,
}

# Sokoban needs gym + gym_sokoban + pkg_resources (setuptools<82). MetamathQA uses legacy gym.
# Defer so other envs (e.g. frozen_lake) still import when setuptools/gym stack is broken.
try:
    from .metamathqa.config import MetaMathQAEnvConfig
    from .metamathqa.env import MetaMathQAEnv

    REGISTERED_ENVS['metamathqa'] = MetaMathQAEnv
    REGISTERED_ENV_CONFIGS['metamathqa'] = MetaMathQAEnvConfig
except ImportError:
    pass

try:
    from .sokoban.config import SokobanEnvConfig
    from .sokoban.env import SokobanEnv

    REGISTERED_ENVS['sokoban'] = SokobanEnv
    REGISTERED_ENV_CONFIGS['sokoban'] = SokobanEnvConfig
except ImportError:
    pass

try:
    from .alfworld.env import AlfredTXTEnv
    from .alfworld.config import AlfredEnvConfig
    REGISTERED_ENVS['alfworld'] = AlfredTXTEnv
    REGISTERED_ENV_CONFIGS['alfworld'] = AlfredEnvConfig
except ImportError:
    pass

try:
    from .webshop.env import WebShopEnv
    from .webshop.config import WebShopEnvConfig
    REGISTERED_ENVS['webshop'] = WebShopEnv
    REGISTERED_ENV_CONFIGS['webshop'] = WebShopEnvConfig
except ImportError:
    pass

try:
    from .search.env import SearchEnv
    from .search.config import SearchEnvConfig
    REGISTERED_ENVS['search'] = SearchEnv
    REGISTERED_ENV_CONFIGS['search'] = SearchEnvConfig
except ImportError:
    pass
