#!/usr/bin/env bash
# Lance le serveur avec le Java du dossier s'il existe, sinon celui du système.
cd "$(dirname "$0")"
JAVA="java"; [[ -x ./jre/bin/java ]] && JAVA="./jre/bin/java"
ARGS=$(ls libraries/net/neoforged/neoforge/*/unix_args.txt | tail -1)
exec "$JAVA" @user_jvm_args.txt @"$ARGS" nogui "$@"
