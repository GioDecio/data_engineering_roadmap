from loguru import logger as _root_logger
from loguru._logger import Logger
from pyspark.sql import SparkSession


class SparkRuntime:
    """
    Dependency-injection container for a Spark application.

    Manages a single SparkSession and logger per process. Pass an existing
    session via `spark` to share it across instances (e.g. in tests).

    Parameters
    ----------
    app_name : str
        Name passed to SparkSession.builder. Defaults to "pyspark_playground".
    spark : SparkSession, optional
        An existing session to use instead of creating a new one.

    Examples
    --------
    Two independent instances share the same underlying session:

    >>> runtime1 = SparkRuntime()
    >>> runtime1.spark  # creates a new SparkSession, caches it in _SPARK
    >>> runtime2 = SparkRuntime()
    >>> runtime2.spark  # finds _SPARK already set, reuses it — no new session

    Inject an existing session (e.g. from a pytest fixture) to keep full control:

    >>> session = SparkSession.builder.master("local").getOrCreate()
    >>> runtime = SparkRuntime(spark=session)
    >>> runtime.spark is session  # True
    """

    # class-level cache to avoid a JVM call across multiple instances
    _SPARK: SparkSession | None = None

    def __init__(
        self, *, app_name: str = "pyspark_playground", spark: SparkSession | None = None
    ) -> None:
        self.app_name = app_name
        self._spark = spark
        self._logger: Logger | None = None

    @property
    def spark(self) -> SparkSession:
        """
        Return the active SparkSession, creating one if needed.

        Resolution order:
        1. Session already resolved for this instance.
        2. Session cached at class level by another instance.
        3. Session already active in the JVM (e.g. injected by a pytest fixture).
        4. Create a new session via SparkSession.builder.

        Returns
        -------
        SparkSession
        """
        if self._spark is not None:  # already resolved for this instance
            return self._spark
        if SparkRuntime._SPARK is not None:  # another instance already created it
            self._spark = SparkRuntime._SPARK
            return self._spark
        active = SparkSession.getActiveSession()  # e.g. injected by pytest fixture
        if active is not None:
            SparkRuntime._SPARK = active
            self._spark = active
            return self._spark
        SparkRuntime._SPARK = SparkSession.builder.appName(self.app_name).getOrCreate()
        self._spark = SparkRuntime._SPARK
        return self._spark

    @property
    def logger(self) -> Logger:
        """
        Return a logger bound to this app_name, creating it if needed.

        Returns
        -------
        Logger
        """
        if self._logger is None:
            self._logger = _root_logger.bind(app_name=self.app_name)
        return self._logger
