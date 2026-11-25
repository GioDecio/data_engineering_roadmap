from loguru._logger import Logger
from pyspark.sql import SparkSession

from pyspark_playground.core.runtime import SparkRuntime


class SparkBase:
    """
    Base class for PySpark scripts.

    Provides `self.spark` and `self.logger` via a shared `SparkRuntime`.
    Subclasses inherit these without managing the session themselves.

    Parameters
    ----------
    runtime : SparkRuntime, optional
        An existing runtime to use. If None, a new one is created internally.

    Examples
    --------
    Minimal usage — let SparkBase create its own session:

    >>> class MyScript(SparkBase):
    ...     def run(self):
    ...         return self.spark.createDataFrame(...)
    >>> MyScript().run()

    Inject a shared runtime (e.g. to share the same session across instances):

    >>> runtime = SparkRuntime()
    >>> script = MyScript(runtime=runtime)
    >>> script.spark is runtime.spark  # True
    """

    def __init__(self, *, runtime: SparkRuntime | None = None) -> None:
        self.runtime = runtime or SparkRuntime()

    @property
    def spark(self) -> SparkSession:
        """
        Return the SparkSession from the runtime.

        Returns
        -------
        SparkSession
        """
        return self.runtime.spark

    @property
    def logger(self) -> Logger:
        """
        Return the logger from the runtime.

        Returns
        -------
        Logger
        """
        return self.runtime.logger
