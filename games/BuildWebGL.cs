// 放到 Unity 项目的 Assets/Editor/ 文件夹里
// 菜单：Tools → Export WebGL (portfolio)
// 导出位置：项目根目录下的 WebGLBuild 文件夹（纯英文路径，避免中文路径问题）

using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;

public class ExportWebGL
{
    [MenuItem("Tools/Export WebGL (portfolio)")]
    public static void Build()
    {
        var scenes = new List<string>();
        foreach (var s in EditorBuildSettings.scenes)
            if (s.enabled) scenes.Add(s.path);

        if (scenes.Count == 0)
        {
            Debug.LogError("Build Settings 里没有启用的场景，先加进去。");
            return;
        }

        // 关掉压缩，避免服务器没配 header 时白屏
        PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Disabled;
        PlayerSettings.runInBackground = true;
        PlayerSettings.defaultWebScreenWidth = 1280;
        PlayerSettings.defaultWebScreenHeight = 720;

        var outDir = Path.Combine(Directory.GetParent(Application.dataPath).FullName, "WebGLBuild");
        Directory.CreateDirectory(outDir);
        var target = Path.Combine(outDir, "index.html");

        var report = BuildPipeline.BuildPlayer(scenes.ToArray(), target, BuildTarget.WebGL, BuildOptions.None);
        Debug.Log("WebGL build: " + report.summary.result + "  →  " + outDir);
        EditorUtility.RevealInFinder(outDir);
    }
}