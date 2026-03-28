import pytest


def test_sklearn_clustering_module() -> None:
    pytest.importorskip("sklearn")
    import clustering as cl
    assert cl.kmeans_labels.shape[0] == 50
    assert cl.dbscan_precomputed.shape[0] == cl.dist_matrix.shape[0]


def test_tensorflow_import_and_tensor() -> None:
    pytest.importorskip("tensorflow")
    import tensorflow_ as tfm
    assert int(tfm.x.shape[0]) == 2


def test_opencv_and_pil_present() -> None:
    pytest.importorskip("cv2")
    pytest.importorskip("PIL")
    import cv_and_pil as cvp
    assert cvp.image_bgr.shape[0] == 64


def test_mysql_helpers_with_sqlite_engine() -> None:
    pytest.importorskip("pymysql")
    pytest.importorskip("sqlalchemy")
    from sqlalchemy import text
    import mysql_ as mq
    eng = mq.mysql_engine("sqlite+pysqlite:///:memory:")
    with eng.connect() as conn:
        assert conn.execute(text("SELECT 1")).scalar() == 1
