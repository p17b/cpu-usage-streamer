from pyspark.sql import DataFrame, streaming

def write_parquet_stream(df: DataFrame, output_path: str, checkpoint_path: str) -> streaming.StreamingQuery:
    """
    Configures and starts a Parquet write stream for the given DataFrame.
    
    Args:
        df: The streaming DataFrame to write.
        output_path: The local directory path to save Parquet files.
        checkpoint_path: The directory path for stream checkpointing.
        
    Returns:
        StreamingQuery: The started streaming query.
    """
    return (
        df.writeStream
        .format("parquet")
        .options(**{
            "checkpointLocation": checkpoint_path,
            "path": output_path
        })
        .trigger(processingTime="60 seconds")
        .start(output_path)
    )
