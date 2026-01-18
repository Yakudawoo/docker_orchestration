docker build --no-cache -t dafs_ft_16

docker run -it -p 8888:8888 \
  -v "$(pwd):/opt/notebooks" \
  -v /var/run/docker.sock:/var/run/docker.sock \
  dafs_ft_16 \
  bash -c "jupyter notebook \
    --notebook-dir=/opt/notebooks \
    --ip=* \
    --no-browser \
    --allow-root \
    --ServerApp.token='' \
    --ServerApp.password='' \
    --ServerApp.disable_check_xsrf=True \
    --ServerApp.allow_origin='*'"

    
