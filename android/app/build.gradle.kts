import java.io.FileInputStream
import java.util.Properties

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

val keystorePropsFile = rootProject.file("keystore.properties")
val keystoreProps = Properties().apply {
    if (keystorePropsFile.exists()) FileInputStream(keystorePropsFile).use { load(it) }
}

// 版本号统一四段：主.次.修订.小版本（与 Windows 端完全一致，见 CONTRIBUTING.md）。
// versionCode 由 versionName 直接算出来，只改这一个字符串，不会再出现两处对不上。
// 映射：主*1000000 + 次*10000 + 修订*100 + 小版本（例：1.4.6.1 → 1040601）。
val appVersionName = "1.4.12.23"
val appVersionCode = appVersionName
    .split(".")
    .map { it.trim().toInt() }
    .let { it[0] * 1_000_000 + it[1] * 10_000 + it[2] * 100 + it[3] }

// F-Droid 路线 A：F-Droid 从源码构建并用它自己的密钥签名。
// FD 版用独立包名与 FD 标识；签名不由本项目配置，release 构建保持未签名，交给 F-Droid 重签。
val fdPackageUrl = "https://f-droid.org/packages/com.neurotracee.pdfmask.fd/"

android {
    namespace = "com.neurotracee.pdfmask"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.neurotracee.pdfmask"
        minSdk = 26
        targetSdk = 34
        versionCode = appVersionCode
        versionName = appVersionName

        // 只打 arm64-v8a
        ndk {
            abiFilters += listOf("arm64-v8a")
        }
    }

    signingConfigs {
        create("release") {
            if (keystorePropsFile.exists()) {
                storeFile = rootProject.file(keystoreProps.getProperty("storeFile"))
                storePassword = keystoreProps.getProperty("storePassword")
                keyAlias = keystoreProps.getProperty("keyAlias")
                keyPassword = keystoreProps.getProperty("keyPassword")
            }
        }
    }

    flavorDimensions += "store"
    productFlavors {
        create("regular") {
            dimension = "store"
            applicationId = "com.neurotracee.pdfmask"
            manifestPlaceholders["appLabel"] = "PDF 隐私打码"
            buildConfigField("boolean", "IS_FDROID", "false")
            buildConfigField("String", "FD_URL", "\"$fdPackageUrl\"")
            // 签名挂在 flavor 而不是 buildType：buildType 的签名会覆盖 flavor，FD 版就签错了。
            if (keystorePropsFile.exists()) {
                signingConfig = signingConfigs.getByName("release")
            }
        }
        create("fd") {
            dimension = "store"
            applicationId = "com.neurotracee.pdfmask.fd"
            versionNameSuffix = "-fd"
            manifestPlaceholders["appLabel"] = "PDF 隐私打码 FD"
            buildConfigField("boolean", "IS_FDROID", "true")
            buildConfigField("String", "FD_URL", "\"$fdPackageUrl\"")
            // 路线 A：由 F-Droid 签名，这里不能挂本项目 keystore，构建出未签名 APK 供 F-Droid 重建。
            signingConfig = null
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            isShrinkResources = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            // 签名不放在 buildType：否则会覆盖 FD flavor 的“不签名”设置。
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
        freeCompilerArgs += listOf("-opt-in=kotlin.RequiresOptIn")
    }

    buildFeatures {
        compose = true
        buildConfig = true
    }

    composeOptions {
        kotlinCompilerExtensionVersion = "1.5.14"
    }

    packaging {
        resources {
            // 许可/声明文件不能一刀切排除：重复的合并保留，保证 APK 内能看到依赖的版权声明
            merges += setOf(
                "META-INF/AL2.0",
                "META-INF/LGPL2.1",
                "META-INF/LICENSE",
                "META-INF/LICENSE.txt",
                "META-INF/NOTICE",
                "META-INF/NOTICE.txt"
            )
            excludes += setOf(
                "META-INF/DEPENDENCIES",
                "META-INF/*.kotlin_module"
            )
        }
    }

    androidResources {
        noCompress += listOf("ttf", "otf", "ttc", "otc", "onnx")
    }

    // OCR 模型只维护一份（仓库根目录 assets/ocr），安卓端直接把根目录 assets 当资源目录，
    // 打进 APK 后路径仍是 assets/ocr/*。这样仓库里不用存两份 15 MB 的模型。
    sourceSets {
        getByName("main") {
            assets.srcDir(rootProject.file("../assets"))
        }
    }

    testOptions {
        unitTests {
            isIncludeAndroidResources = true
            all {
                it.systemProperty(
                    "robolectric.dependency.repo.url",
                    "https://maven.aliyun.com/repository/public"
                )
                it.systemProperty("robolectric.logging", "stdout")
            }
        }
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.4")
    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.8.4")
    implementation("androidx.activity:activity-compose:1.9.1")

    implementation(platform("androidx.compose:compose-bom:2024.06.00"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-core")

    implementation("androidx.window:window:1.3.0")
    implementation("androidx.documentfile:documentfile:1.0.1")

    implementation("com.tom-roush:pdfbox-android:2.0.27.0")

    // 无文字层 PDF（扫描件/拍照件）的端侧 OCR 推理，CPU 即可，不需要 GPU
    implementation("com.microsoft.onnxruntime:onnxruntime-android:1.20.0")

    debugImplementation("androidx.compose.ui:ui-tooling")

    testImplementation("junit:junit:4.13.2")
    testImplementation("org.jetbrains.kotlin:kotlin-test:1.9.24")
    // 单元测试用桌面版 PDFBox 验证识别引擎（与 Android 版 API 同构）
    testImplementation("org.apache.pdfbox:pdfbox:2.0.27")
    // 在 JVM 上真实渲染 Compose 界面并截图，用于核对各种屏幕比例下的布局
    testImplementation("org.robolectric:robolectric:4.12.2")
    testImplementation("androidx.test:core-ktx:1.6.1")
    testImplementation("androidx.test.ext:junit:1.2.1")
    testImplementation("androidx.compose.ui:ui-test-junit4")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
}

// Compose 控件测试需要 ui-test-manifest 里的 ComponentActivity，而它只链在 debug 变体上，
// 所以这条测试只在 testDebugUnitTest 里跑；release 变体按包名排除，避免整轮测试变红。
tasks.withType<Test>().configureEach {
    if (name.contains("Release")) {
        filter { excludeTestsMatching("com.neurotracee.pdfmask.ThanksQrLongPressTest") }
    }
}
